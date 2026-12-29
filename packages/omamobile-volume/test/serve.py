#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""test/all runs this inside its private PipeWire: test/serve.py PROGRAM DIR"""
import json, os, subprocess, sys, threading, time

vol, d = sys.argv[1:]
p = subprocess.Popen([vol, "serve"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, bufsize=1)
said, bad = [], []


def read():
    for line in p.stdout:
        said.append((time.monotonic(), json.loads(line)))


threading.Thread(target=read, daemon=True).start()


def check(what, ok, why=""):
    print(("ok - serve: " if ok else "not ok - serve: ") + what + ("" if ok else ": %s" % (why,)))
    if not ok:
        bad.append(what)


def box(line):
    p.stdin.write(line + "\n")


def key(way):
    subprocess.run([vol, "key", way], check=True)


def fifo(line):
    with open(os.environ["XDG_RUNTIME_DIR"] + "/omamobile-volume.fifo", "w") as f:
        f.write(line + "\n")


def last():
    return said[-1][1]


def until(cond, seconds=4):
    end = time.monotonic() + seconds
    while time.monotonic() < end:
        if said and cond(last()):
            return True
        time.sleep(0.01)
    return False


def real():
    return {r: int(subprocess.run([vol, "get", r], capture_output=True, text=True).stdout) for r in ("media", "ring", "alarm", "call")}


def presses(role, ways, pause):
    """Press; every drawn level of the role goes the way of the keys, nothing else moves; the end is really set"""
    start, was, n = last()["levels"][role], real(), len(said)
    for way in ways:
        fifo(way); time.sleep(pause)
    time.sleep(1.2)
    drawn = [s for _, s in said[n:]]
    check("%s, %s: it is the box's volume all the time" % (role, ways[0]), all(s["role"] == role for s in drawn if s["open"]), {s["role"] for s in drawn})
    levels = [start] + [s["levels"][role] for s in drawn]
    turns = [w for i, w in enumerate(ways) if not i or ways[i - 1] != w]
    seen = ["up" if b > a else "down" for a, b in zip(levels, levels[1:]) if a != b]
    seen = [w for i, w in enumerate(seen) if not i or seen[i - 1] != w]
    check("%s: drawn as pressed (%s)" % (role, ", ".join(turns)), seen == turns, levels)
    now = real()
    check("%s: the others are as before" % role, all(now[r] == was[r] for r in was if r != role), (was, now))
    check("%s: set to what is drawn" % role, now[role] == levels[-1], (now[role], levels[-1]))


check("it serves", until(lambda s: s["serving"]), said[-1:])
time.sleep(0.3)
check("the levels", {r: last()["levels"][r] for r in ("media", "ring", "alarm")} == {"media": 50, "ring": 30, "alarm": 70}, last())
t = time.monotonic(); fifo("peek"); until(lambda s: s["open"], 1); ms = (time.monotonic() - t) * 1000
check("a press is answered within 40 ms", ms < 40, "%d ms" % ms)
presses("media", ["up"] * 3 + ["down"] * 3, 0.12)
presses("media", ["up"] * 10 + ["down"] * 10, 0.02)
check("the box goes after 3 s", until(lambda s: not s["open"], 3))
key("up"); check("`omamobile-volume key` is left to it", until(lambda s: s["levels"]["media"] == 55 and s["open"], 1), last())
box("close"); check("a tap beside it", until(lambda s: not s["open"], 1)); time.sleep(1)

# presses that finish out of order are applied in the order they were made
fifo("peek 1"); fifo("peek 2"); n = len(said); fifo("up 2"); time.sleep(0.05); held = [x["levels"]["media"] for _, x in said[n:]]
fifo("down 1"); time.sleep(0.1); got = [x["levels"]["media"] for _, x in said[n:]]
check("in the order of the presses", set(held) <= {55} and set(got) <= {50, 55} and got[-1] == 55, (held, got))
fifo("peek 3"); fifo("peek 4"); fifo("up 4"); fifo("no 3"); check("a photo is no press", until(lambda s: s["levels"]["media"] == 60, 0.3), last())
fifo("peek 5"); fifo("peek 6"); fifo("down 6"); check("nobody waits for one that never answers", until(lambda s: s["levels"]["media"] == 55, 1), last())
box("close"); time.sleep(1)

# a call: the sink says 10, the call itself is at 100 (the fault of 29 Dec)
open(d + "/incall", "w").write("true"); open(d + "/step", "w").write("10")
box("calls ringing-in"); until(lambda s: s["ringing"]); n = len(said); fifo("peek"); time.sleep(0.2)
check("a call rings: no box for the press that silences it", not any(s["open"] for _, s in said[n:]))
fifo("silenced"); until(lambda s: not s["ringing"]); presses("ring", ["down", "down"], 0.1); box("close"); time.sleep(0.8)
box("calls active"); until(lambda s: s["inCall"] and s["levels"]["call"] == 100)
check("in a call: Calls, at the call's own level", last()["now"] == "call" and last()["levels"]["call"] == 100, last())
presses("call", ["down"] * 3 + ["up"] * 3, 0.15)
presses("call", ["down"] * 10 + ["up"] * 10, 0.02)
time.sleep(3)
presses("call", ["down"] * 6, 0.05)
check("in a call down to the quietest that differs", last()["levels"]["call"] == 20, last()["levels"])
fifo("up"); time.sleep(0.2); music = subprocess.Popen(["pw-play", "-P", "{ media.role = \"Alarm\" }", d + "/tone.wav"]); time.sleep(1)
fifo("up"); time.sleep(0.3)
check("something else plays: still Calls", last()["role"] == "call" and last()["levels"]["call"] == 60, last())
music.kill(); open(d + "/incall", "w").write("false"); box("calls none"); time.sleep(3.2)
check("after the call: Media", last()["now"] == "media", last())

# a volume chosen while its sound plays stays when the sound has ended
ring = subprocess.Popen(["pw-play", "-P", "{ media.role = \"Notification\" }", d + "/tone.wav"]); until(lambda s: s["now"] == "ring")
fifo("up"); time.sleep(0.2); ring.kill(); ring.wait(); time.sleep(1); n = real()["media"]; fifo("up"); time.sleep(0.8)
check("kept until the box has gone", last()["role"] == "ring" and real()["media"] == n and real()["ring"] == last()["levels"]["ring"], last())
box("close"); time.sleep(0.8)

# the finger
box("expand"); box("hold")
for i in range(20):
    box("set media %d %d" % (30 + i, i + 1)); time.sleep(0.01)
check("a drag: the last one counts and is acknowledged", until(lambda s: s["ack"] == 20) and last()["levels"]["media"] == 49, last())
time.sleep(1); check("and is set", real()["media"] == 49, real())
box("set alarm 0 21"); time.sleep(0.5); check("alarms never under 10", last()["levels"]["alarm"] == 10 == real()["alarm"], real())
box("release"); box("mute media"); check("muted", until(lambda s: "media" in s["muted"], 2)); time.sleep(1)
check("really", "media" in last()["muted"])
subprocess.run([vol, "set", "ring", "40"]); check("set by somebody else: it follows", until(lambda s: s["levels"]["ring"] == 40, 2), last())
fifo("down quiet"); time.sleep(0.2)
p.stdin.close(); check("it ends with the shell", p.wait(5) == 0)
r = subprocess.run([vol, "key", "up"], capture_output=True, text=True, timeout=10)
check("without it the keys do their own work", '"role"' in r.stdout, r)
sys.exit(1 if bad else 0)
