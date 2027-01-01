The mipi-panel.dtbo included here is for the R36S with display "panel 4".
The system recognises the other displays of the R36S and then ignores it.
If the screen stays black, hold VOLUME UP while switching on until the light turns green:
each time, the console tries the next display. The choice is kept in extlinux/extlinux.conf
(panel_generic_dsi.panel=...). Only a display that is not in the list needs its own mipi-panel.dtbo.
Its source is projects/ROCKNIX/devices/RK3326/packages/u-boot/sources/overlays/r36s-panel4.dts
in https://github.com/lucasmfabris/SkullOS

Here your device tree overlays live.
Currently only mipi-panel.dtbo is expected which is intended for display driver stuff.

For R36s, rg351*-v2 and maybe other devices you may need to put a proper mipi-panel.dtbo
to make display work.
See https://rocknix.org/devices/unbranded/game-console-r35s-r36s/#new-displays-r36s-of-year-2024

Despite the name, mipi-panel.dtbo is also abused for quite a complex tuning
of EE clones of year 2025, but in this case the overlay is usually generated automatically.
In some cases (something is misdetected) you may want to replace mipi-panel.dtbo
with whatever you need.
See https://rocknix.org/devices/unbranded/EE-clones/#in-case-of-issues-with-displaysoundetc
