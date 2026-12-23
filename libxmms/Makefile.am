xmmsincludedir = $(includedir)/xmms

lib_LTLIBRARIES = libxmms.la

libxmms_la_LDFLAGS = -export-dynamic -version-info 4:1:3
libxmms_la_LIBADD = @GTK_LIBS@ @LTLIBINTL@ @LTLIBICONV@
AM_CPPFLAGS = @GTK_CFLAGS@ -I$(top_srcdir)

libxmms_la_SOURCES = \
configfile.c configfile.h \
xmmsctrl.c xmmsctrl.h \
dirbrowser.c dirbrowser.h \
util.c util.h \
formatter.c formatter.h \
titlestring.c titlestring.h \
xentry.c xentry.h \
xconvert.c xconvert.h \
charset.c charset.h

xmmsinclude_HEADERS = configfile.h xmmsctrl.h dirbrowser.h util.h formatter.h titlestring.h
