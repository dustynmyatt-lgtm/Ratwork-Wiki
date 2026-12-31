---
title: "Alarms, sound and music"
layout: default
parent: "Power, lights and sound"
nav_order: 3
---

# Alarms, sound and music

**Short version:** alerts can play from your Ratwork screens — no sound block required. Build a **Ratwork Alarm** if you want a dedicated speaker. Music is per player now, so a faction mate hitting play won't blast everyone.

## Sound from your screens

Lighting voice, threat alarms and self-destruct warnings all play from your Ratwork LCDs. Lights voice is on by default.

If you already have a sound block or a Ratwork Alarm set up, that path still takes over, so you won't hear things twice.

## Alert sounds in multiplayer

In multiplayer, the selected sound (and its volume and loop) are set first, and Play follows half a second later. That way other players hear the sound that was just chosen, not the previous one. Single player has no delay. This covers Ratwork Alarm blocks, the self-destruct and shield sirens, and music and voice lines on sound blocks. Screen audio on LCDs already sends the sound and the trigger together, so it didn't have this problem.

When several different alerts first appear in the very same moment, only the most severe is voiced. That's on purpose, so you don't get a wall of speech.

## Muting miners

Turn on **MUTE MINERS** on a base's **OPS > AUTO-MINING > AUTOMINE FLEET** page to silence the Ratwork voice lines and alert sounds of automining miners. It's off by default, saved on your own PC, and only affects you. See [AUTOMINE FLEET](Automining.md#automine-fleet).

## Ratwork Alarm

- Critical = klaxon, Warning = beep, Info = chime. Info is muted by default.
- Each alert rings once, then again only after it's been clear for a bit.
- **Play from**: make the alarm sound from other blocks you pick (up to 16).
- Voice lines also play on Ratwork Alarms and sound blocks named `[Ratwork]`.

## Quiet Radio

- Music you start on your pad or holo is just for you. It never changes a Hub radio, and nobody else hears it.
- The base radio on a Hub **MUSIC** page is only heard by people who turn on **Hear shared music**. It's off by default, saved on your PC. You'll find the toggle on Hub MUSIC and on the pad **SETTINGS** page.
- **STOP** on any pad, holo or LCD surface stops what *you* hear. It doesn't shut the base radio off for everyone else.
- **STOP RADIO FOR EVERYONE** on Hub MUSIC turns the base radio itself off.
- Chat: `/ratwork music shared on|off | stop`. With no extra word, it prints your setting.

The MUSIC page still has play, stop, next, playlists, volume and loop.

My band East Texas Adrenaline is on there too, free to play while you build. https://easttexasadrenaline.com

## See also

- [What's new](Whats-New.md)
- [Alerts and security](Alerts-and-Security.md)
- [Lighting](Lighting.md)

[← Back to Home](index.md)
