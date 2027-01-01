# SPDX-License-Identifier: GPL-2.0

PKG_NAME="es-theme-skullos"
PKG_LICENSE="CUSTOM"
PKG_SITE="https://github.com/lucasmfabris/SkullOS"
PKG_DEPENDS_TARGET="toolchain"
PKG_LONGDESC="SkullOS theme: white text on black, dark gray on white, or white on dark gray"
PKG_TOOLCHAIN="manual"

makeinstall_target() {
  mkdir -p ${INSTALL}/usr/share/themes/${PKG_NAME}
    cp -rf ${PKG_DIR}/sources/* ${INSTALL}/usr/share/themes/${PKG_NAME}

  # Also used by the in-game messages and as the default font of the menus
  mkdir -p ${INSTALL}/usr/share/fonts/rainyhearts
    cp ${PKG_DIR}/sources/fonts/rainyhearts.ttf ${INSTALL}/usr/share/fonts/rainyhearts
}
