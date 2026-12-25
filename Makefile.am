SUBDIRS = libxmms xmms Output Input Effect General Visualization wmxmms po

bin_SCRIPTS = xmms-config

EXTRA_DIST = xmms.1.in README.md docs/XMMS.md docs/xmms-vu.png xmms.spec.in FAQ xmms.m4

m4datadir = $(datadir)/aclocal
m4data_DATA = xmms.m4

man_MANS = xmms.1 wmxmms.1
CLEANFILES = xmms.1

# Expand the installation directory fully for the man page.
xmms.1: $(srcdir)/xmms.1.in Makefile
	$(AM_V_GEN)$(SED) -e 's|%datadir%|$(datadir)|g' -e 's|%VERSION%|$(VERSION)|g' $< > $@

# Exercise the uninstalled player and the helper used by external plugins.
check-local:
	test "$$(./xmms-config --version)" = "$(VERSION)"
	test "$$(./xmms-config --plugin-dir)" = "$(plugindir)"
if !CROSS_COMPILING
	test "$$(./xmms/xmms --version)" = "$(PACKAGE) $(VERSION)"
endif
