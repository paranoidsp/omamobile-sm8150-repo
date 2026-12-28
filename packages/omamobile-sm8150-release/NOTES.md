# v1.5.0

Status: released. Created 2026-12-29T00:37:24+05:30.
Reference: op7: pacman -Q over ssh.

## What changed

Network details in Settings, a DNS choice that holds on mobile data, a first call that rings after a restart, and fixes in the keyboard, Settings and notices since v1.4.0.
Tried on one OnePlus 7 (no SIM card). The OnePlus 7T has not had this whole set.

### New

- **Network details** (Settings, or hold the Wi-Fi or mobile data tile): addresses, the DNS servers really asked and whether that is encrypted, signal, data used today, a connection test. Read only while the page is open; the phone's IMEI and numbers wait for a tap.

### Fixed

- The first call after a restart rings. Before, it could come in silently and be logged as missed. Proven with a made-up call, not yet with a real one.
- With a DNS server chosen, names on mobile data go only there; before, the mobile network's own servers were asked too. A choice made earlier is fixed by the update. Not tried over mobile data.
- Keyboard: sliding left from Backspace removes words in web pages every time.
- Notices about the battery leave the screen, the history and the lock screen.
- Settings: several pages show the present state again after changes made elsewhere, and night light and quiet times still end after a wrong clock was put right.

### Also changed, not tried on a phone

- With a DNS server chosen, a hotel or airport login page can open: that network's own name server is asked for the login page only, and the phone says so.
- Spinners and the recording dot use less battery while they show.
- With the screen off, the desktop dock's watcher sleeps until a screen is plugged in, instead of waking twice a second.
- After a restart without a shutdown, the phone's own record says how long it had been awake, and when the power key was still held.

### Known faults

- The mobile band is not shown: the modem service gives it only to the administrator.
- The known faults of v1.4.0 still hold.

### Battery stats (omamobile-battery-stats 0.6.6)

- A battery notice that no longer holds also leaves the lock screen: the shell is told to forget it, not only to take it away.

### Crash records (omamobile-crash-forensics 0.1.4)

- The record of each start says how long the one before was awake, so that restarts can be counted against time in use.
- After a restart without a shutdown, the record says "power key held N s before the end" when the power key was still down, so a forced restart by the key can be told from a crash. Only the power and volume keys are read, never the keyboard or the touchscreen.
- The end of the previous start is read from memory that survives a restart even when that memory has filled up and lost its first line.

### Both phones (omamobile-device-sm8150-oneplus 0.13.1)

- With the screen off and no screen plugged in, the desktop dock's watcher sleeps instead of waking twice a second.

### Settings (omamobile-settings 0.2.0-75)

- Airplane mode no longer says "asks to keep" on its row in Settings; its detail page notes that a tap stays while remote callers ask.
- An open page notices every subsequent journal change in `refs/heads/phone/` (inotify is non-recursive), and the Hotspot page refreshes live status when returning to the app without overwriting unsaved edits.
- A pending change whose background timer died reverts when `omamobile-set pending` or `tick` runs instead of staying at "reverts in 0 s".
- Hotspot rename checks whether the hotspot was turned off by hand (before start, user disconnect, Wi-Fi off, or another connection on the device) before restarting with the old name and password.
- Night light and Do not disturb schedules keep "off by hand" when the clock jumps backwards (wrong boot clock or timezone shift back) and clear it when the window ends or schedule times are edited.
- Network details shows the data each link carried today, where the battery statistics are installed (else since the phone started).
- With a DNS server chosen, a Wi-Fi login page (hotel, airport) can open: until you are logged in, that Wi-Fi's own name server is asked for the login page only, and the phone says so. Everything else keeps your choice. Needs the phone shell of the same round.
- A server chosen in Omarchy's own DNS menu is asked alone on mobile data too.
- Applying this to an earlier choice leaves every connection as it is (0.2.0-72 restarted the name service).
- With a DNS server chosen, names on mobile data now go only there. Before, the mobile network's own servers were asked too, often unencrypted. A choice made earlier is fixed by the update itself.
- Settings > Network details: what is in use now, which DNS servers are really asked and whether that is encrypted, and for Wi-Fi and mobile data the addresses, signal and more. Tap a value to copy it. A test of the connection and the phone's IMEI and numbers are behind their own buttons. Read only while the page is open.

### Phone shell (omamobile-shell 0.2.189-1.7)

- Hold the Wi-Fi or the mobile data tile to see Network details (addresses, DNS, signal). The arrow on the Wi-Fi tile still opens the list of networks. The system monitor's Network part has a Details link to the same page. Needs Settings 0.2.0-74 or newer.
- With a DNS server chosen, a Wi-Fi login page can open: until you are logged in, that Wi-Fi's own name server is asked for the login page only, and a notice says so. Needs Settings 0.2.0-73 or newer.
- Spinners and the recording dot move a few times a second instead of at every picture, so they use less battery while they show.

### Keyboard (squeekboard-omamobile 1.43.1-42)

- Sliding left from Backspace over words: now and then, in web pages, the words stayed. Now they go.

## Package versions since v1.4.0

- omamobile-battery-stats 0.6.5-1 -> 0.6.6-1  (built by hand src=paranoidsp/omamobile-battery-stats@470e3e9:.)
- omamobile-crash-forensics 0.1.2-1 -> 0.1.4-1  (built by hand src=paranoidsp/omamobile-crash-forensics@76aaf12:.)
- omamobile-device-sm8150-oneplus 0.13.0-1 -> 0.13.1-1  (built by hand src=paranoidsp/omamobile@452c3f80:packages/omamobile-device-sm8150-oneplus)
- omamobile-settings 0.2.0-70 -> 0.2.0-75  (built by hand src=paranoidsp/omamobile@79b1a3d6:packages/omamobile-settings)
- omamobile-settings-app 0.2.0-70 -> 0.2.0-75  (built by hand src=paranoidsp/omamobile@79b1a3d6:packages/omamobile-settings)
- omamobile-shell 0.2.189-1.5 -> 0.2.189-1.7  (built by hand src=paranoidsp/omamobile@ca228780:packages/omamobile-shell)
- omatel-agent 0.2.4-4 -> 0.2.4-5  (built by hand src=paranoidsp/omamobile@00698315:packages/omatel)
- squeekboard-omamobile 1.43.1-41 -> 1.43.1-42  (built by hand src=paranoidsp/omamobile-sm8150-repo@711c568:packages/squeekboard-omamobile)

## Commits (packages without a changelog entry)

### omatel-agent 0.2.4-4 -> 0.2.4-5

- 00698315 omatel-agent 0.2.4-5: the first call after a restart rings

## Kernels

- op7: 7.0.0-sm8150-omamobile-r23 (boot_b unverified)
- op7t: 7.0.0-sm8150-omamobile-r23 (boot_b unverified)

Regression status per release: `tools/regressions.py list` (runs labelled with this version).
