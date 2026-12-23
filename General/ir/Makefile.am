lib_LTLIBRARIES = libir.la

libdir = $(plugindir)/$(GENERAL_PLUGIN_DIR)

libir_la_LDFLAGS = @PLUGIN_LDFLAGS@
libir_la_LIBADD = @GTK_LIBS@

libir_la_SOURCES =    \
ir.c \
ir.h \
irman.h \
configure.c \
about.c \
irio.c \
irfunc.c

AM_CPPFLAGS = @GTK_CFLAGS@ -I$(top_srcdir)
