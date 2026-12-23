if HAVE_MIKMOD

lib_LTLIBRARIES = libmikmod.la

endif

libdir = $(plugindir)/$(INPUT_PLUGIN_DIR)

AM_CPPFLAGS = @GTK_CFLAGS@ @LIBMIKMOD_CFLAGS@ -I$(top_srcdir)
libmikmod_la_LDFLAGS = @PLUGIN_LDFLAGS@
libmikmod_la_LIBADD = @GTK_LIBS@ \
@LIBMIKMOD_LIBS@

libmikmod_la_SOURCES = drv_xmms.c mikmod-plugin.h plugin.c mikmod.xpm
