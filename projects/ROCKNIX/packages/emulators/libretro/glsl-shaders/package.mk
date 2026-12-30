# SPDX-License-Identifier: GPL-2.0
# Copyright (C) 2024-present ROCKNIX (https://github.com/ROCKNIX)

PKG_NAME="glsl-shaders"
PKG_VERSION="cba01a48b0974a1232bea68d999a7c21bc4c233e"
PKG_SHA256="e50f298219f442efa07ca2a3ca27639884b7b14bf0098c7aa7cc5a9bc7307338"
PKG_LICENSE="GPL-2.0-or-later AND MIT AND ISC AND CC0-1.0"
PKG_SITE="https://github.com/libretro/glsl-shaders"
PKG_URL="${PKG_SITE}/archive/${PKG_VERSION}.tar.gz"
PKG_DEPENDS_TARGET="toolchain"
PKG_LONGDESC="Common GLSL shaders for RetroArch"
PKG_TOOLCHAIN="manual"

makeinstall_target() {
  # Install only the shaders in shaders.list, which have a clear licence
  mkdir -p ${INSTALL}/usr/share/glsl-shaders
  for FILE in $(sed -e '/^#/d' -e 's/.*|//' ${PKG_DIR}/shaders.list); do
    install -D -m 0644 ${PKG_BUILD}/${FILE} ${INSTALL}/usr/share/glsl-shaders/${FILE} || exit 1
  done
  cp ${PKG_DIR}/shaders.list ${INSTALL}/usr/share/glsl-shaders/LICENCES.txt
}
