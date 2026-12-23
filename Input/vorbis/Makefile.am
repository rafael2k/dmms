if HAVE_VORBIS

lib_LTLIBRARIES = libvorbis.la

endif

libdir = $(plugindir)/$(INPUT_PLUGIN_DIR)

AM_CPPFLAGS = @GTK_CFLAGS@ @VORBIS_CFLAGS@ -I$(top_srcdir)
libvorbis_la_LDFLAGS = @PLUGIN_LDFLAGS@
libvorbis_la_LIBADD = @GTK_LIBS@ @VORBIS_LIBS@ \
@LTLIBICONV@

libvorbis_la_SOURCES = \
vorbis.c vorbis.h \
configure.c \
http.c http.h \
fileinfo.c \
vcedit.c vcedit.h
