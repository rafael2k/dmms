if HAVE_VUMETER

vumeterltlibs = libvumeter.la
vumetersources = plugin_main.c plugin_dialogs.c plugin_configs.c plugin_skin.c \
		 plugin_helper.c plugin_worker.c plugin_image.c

else

vumeterltlibs =
vumetersources =

endif

EXTRA_DIST = plugin_main.c plugin_dialogs.c plugin_configs.c plugin_skin.c \
	     plugin_helper.c plugin_worker.c plugin_image.c \
	     plugin_main.h plugin_dialogs.h plugin_skin.h plugin_helper.h \
	     plugin_worker.h plugin_image.h plugin_icon.xpm \
	     skins/Default skins/Led_o_meter

lib_LTLIBRARIES = $(vumeterltlibs)

libdir = $(plugindir)/$(VISUALIZATION_PLUGIN_DIR)

libvumeter_la_LDFLAGS = @PLUGIN_LDFLAGS@
libvumeter_la_LIBADD = @GTK_LIBS@ @PNG_LIBS@

libvumeter_la_SOURCES = $(vumetersources)

noinst_HEADERS = plugin_main.h plugin_dialogs.h plugin_skin.h plugin_helper.h \
		 plugin_worker.h plugin_image.h plugin_icon.xpm

AM_CPPFLAGS = @GTK_CFLAGS@ @PNG_CFLAGS@ @XMMS_DEFINES@ -DSKINDIR=\"$(datadir)/xmms\" \
	   -I$(top_srcdir)

if HAVE_VUMETER
defaultskindir = $(datadir)/xmms/VU_Meter_skins/Default
defaultskin_DATA = $(wildcard $(srcdir)/skins/Default/*)
ledskindir = $(datadir)/xmms/VU_Meter_skins/Led_o_meter
ledskin_DATA = $(wildcard $(srcdir)/skins/Led_o_meter/*)
endif
