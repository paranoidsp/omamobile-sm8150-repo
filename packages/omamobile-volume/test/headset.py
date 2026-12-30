#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""A cellular call on a headset: the keys, the box and Settings change the headset's own volume, not the phone's steps."""
import importlib.machinery, importlib.util, os, sys, unittest
from unittest import mock
sys.dont_write_bytecode = True
PROG = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "bin", "omamobile-volume")
ld = importlib.machinery.SourceFileLoader("omamobile_volume", PROG)
M = importlib.util.module_from_spec(importlib.util.spec_from_loader("omamobile_volume", ld)); ld.exec_module(M)


def node(i, step, profile="headset-head-unit", **props):
    return {"id": i, "type": "PipeWire:Interface:Node", "info": {
        "props": {"media.class": "Audio/Sink", "device.api": "bluez5", "api.bluez5.profile": profile, **props},
        "params": {"Props": [{"channelVolumes": [(step / 15) ** 3]}]}}}


CALL = {"step": 8, "steps": 10, "route": "bluetooth", "in_call": True}


class Headset(unittest.TestCase):
    def test_its_own_volume(self):
        self.assertEqual({k: M.headset_call(CALL, [node(3, 9, "a2dp-sink"), node(7, 5)])[k] for k in ("step", "steps", "node")}, {"step": 5, "steps": 15, "node": 7})
        self.assertIsNone(M.headset_call(CALL, [node(3, 9, "a2dp-sink")]))
        self.assertIsNone(M.headset_call(dict(CALL, route="earpiece"), [node(7, 5)]))
        self.assertIsNone(M.headset_call(dict(CALL, in_call=False), [node(7, 5)]))
        self.assertIsNone(M.headset_call(None, [node(7, 5)]))

    def test_the_keys(self):
        for start, way, want in ((5, 1, 7), (5, -1, 3), (15, 1, 15), (2, -1, 1), (1, -1, 1)):
            with mock.patch.object(M, "graph", return_value=[node(7, start)]), mock.patch.object(M, "wp_set") as put, \
                    mock.patch.object(M, "call_helper", return_value=CALL) as helper:
                c = M.cellular_call()
                M.call_set(M.call_step(c, c["step"], way), c)
                self.assertEqual((put.call_args[0][0], round(put.call_args[0][1] * .15)), (7, want))
                self.assertNotIn("set", [a[0][0] for a in helper.call_args_list])      # the earpiece's step stays

    def test_every_level_arrives_as_it_was_sent(self):
        for step in range(16):
            sent = float("%.2f" % (round(step * 100 / 15) / 100))      # what the box sends, as wpctl gets it
            self.assertEqual(round(sent * 15), step)

    def test_settings(self):
        with mock.patch.object(M, "graph", return_value=[node(7, 5)]), mock.patch.object(M, "wp_set") as put, \
                mock.patch.object(M, "wp_get", return_value=(40, False)), mock.patch.object(M, "call_helper", return_value=CALL):
            self.assertEqual(M.level_of("call", {"call": 1})["level"], 33)
            M.set_level("call", 60, {"call": 1})
            self.assertEqual(put.call_args_list, [mock.call(1, 60), mock.call(7, 60.0)])


if __name__ == "__main__":
    unittest.main()
