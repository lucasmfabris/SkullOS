#!/bin/bash
# SPDX-License-Identifier: GPL-2.0-or-later
# Copyright (C) 2024 ROCKNIX (https://github.com/ROCKNIX)

### setup is the same
. $(dirname $0)/es_settings

### Wait until sway has a screen ready, or EmulationStation fails and is only restarted 2 seconds later
for TRY in {1..50}
do
  swaymsg -t get_outputs 2>/dev/null | jq -e 'any(.[]; .active)' >/dev/null 2>&1 && break
  sleep 0.1
done

### Pre-rotate the frontend and the games it starts where the plane can't rotate the mode
ES_MODE=$(cat /sys/class/drm/card*-"${WLR_CON}"/modes 2>/dev/null | head -n1)
prerotate_env "${WLR_CON_TRANSFORM}" "${ES_MODE%%x*}"

scanout_reset_stale

emulationstation --log-path /var/log --no-splash
