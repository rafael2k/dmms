AC_PREREQ([2.69])
AC_INIT([xmms], [1.2.11])
AC_CONFIG_SRCDIR([xmms/main.c])
AC_CONFIG_AUX_DIR([build-aux])
AC_CONFIG_MACRO_DIRS([m4])
AC_CONFIG_HEADERS([config.h xmms/i18n.h])
AM_INIT_AUTOMAKE([1.16 foreign subdir-objects])
AM_SILENT_RULES([yes])
AC_CANONICAL_HOST
AC_USE_SYSTEM_EXTENSIONS
AC_PROG_CC
AC_SUBST([CROSS_COMPILING], [$cross_compiling])
AM_CONDITIONAL([CROSS_COMPILING], [test "x$cross_compiling" = xyes])
AM_PROG_AS
LT_INIT
AC_C_BIGENDIAN
XMMS_AS_NOEXECSTACK

dnl XMMS uses GTK+ 1.2 callbacks with unspecified arguments. In C23, ()
dnl means no arguments. The GTK+ headers also rely on GNU extern inline.
AS_IF([test "x$GCC" = xyes], [AM_CFLAGS="-std=gnu17 -fgnu89-inline"])
AC_SUBST([AM_CFLAGS])

PKG_PROG_PKG_CONFIG
PKG_CHECK_MODULES([GTK], [gtk+ >= 1.2.2 gthread >= 1.2.2])
AC_CHECK_HEADERS([pthread.h], [], [AC_MSG_ERROR([POSIX threads are required])])
AC_SEARCH_LIBS([pthread_create], [pthread pthreads c_r], [],
    [AC_MSG_ERROR([POSIX threads are required])])
AC_SEARCH_LIBS([dlopen], [dl])
AC_SEARCH_LIBS([nanosleep], [rt posix4])
AC_SEARCH_LIBS([sched_setscheduler], [rt posix4])

AM_ICONV
AM_GNU_GETTEXT_VERSION([0.19.8])
AM_GNU_GETTEXT_REQUIRE_VERSION([0.19.8])
AM_GNU_GETTEXT([external])

PKG_CHECK_MODULES([SM], [sm ice],
    [AC_DEFINE([WITH_SM], [1], [Support X11 session management])], [:])
PKG_CHECK_MODULES([VM], [xxf86vm],
    [AC_DEFINE([XF86VIDMODE], [1], [Support XF86VidMode])], [:])
PKG_CHECK_MODULES([Z], [zlib],
    [AC_DEFINE([HAVE_LIBZ], [1], [Support compressed ID3 frames])], [:])

dnl Optional plugins default to auto. An explicit --enable-foo requires
dnl the dependency, so package builds cannot silently omit a plugin.
XMMS_PLUGIN([alsa], [ALSA], [alsa >= 0.9.0], [ALSA output])
XMMS_PLUGIN([esd], [ESD], [esound], [ESound output])
XMMS_PLUGIN([mikmod], [LIBMIKMOD], [libmikmod >= 3.1.5], [MikMod input])
XMMS_PLUGIN([vorbis], [VORBIS], [ogg vorbis >= 1.0 vorbisfile], [Ogg Vorbis input])
XMMS_PLUGIN([flac], [FLAC], [flac], [FLAC input])
XMMS_PLUGIN([mp4], [MP4], [faad2], [MP4/AAC input])
XMMS_PLUGIN([vumeter], [PNG], [libpng], [Analog VU meter])
XMMS_PLUGIN([opengl], [OPENGL], [gl], [OpenGL spectrum analyzer])

AC_ARG_ENABLE([one-plugin-dir],
[  --enable-one-plugin-dir  use a single plugin dir [default=no]],,
		enable_one_plugin_dir="no")

AC_ARG_ENABLE([user-plugin-dir],
[  --disable-user-plugin-dir disable per-user plugin dir],,
		enable_user_plugin_dir="yes")

AC_ARG_WITH([dev-dsp],
  [  --with-dev-dsp=path     Path to OSS DSP data pipe, default is /dev/dsp.],
	dev_dsp="$withval", dev_dsp="/dev/dsp")
AC_DEFINE_UNQUOTED([DEV_DSP],["$dev_dsp"], [Path to OSS DSP, really just a data pipe, default is /dev/dsp.])

AC_ARG_WITH([dev-mixer],
  [  --with-dev-mixer=path   Path to OSS sound mixer, default is /dev/mixer.],
	dev_mixer="$withval", dev_mixer="/dev/mixer")
AC_DEFINE_UNQUOTED([DEV_MIXER],["$dev_mixer"], [Path to OSS mixer, default is /dev/mixer.])

AC_ARG_WITH([cdda-device],
  [  --with-cdda-device=path Path to default cdaudio device.],
  AC_DEFINE_UNQUOTED([CDDA_DEVICE],["$withval"], [Path to default cdaudio device.]))

AC_ARG_WITH([cdda-dir],
  [  --with-cdda-dir=path    Path to default cdaudio directory.],
  AC_DEFINE_UNQUOTED([CDDA_DIRECTORY],["$withval"], [Path to default cdaudio directory.]))

dnl ***
dnl *** If {type}_PLUGINS is defined, it should be a comma or space separated
dnl *** list of plugins that should be built, e.g.,
dnl *** INPUT_PLUGINS="mpg123,cdaudio cdin".  If variable is not defined, all
dnl *** buildable plugins are compiled.  This stuff makes life easier for
dnl *** automated builds that want to disable certain plugins.
dnl ***
for class in EFFECT GENERAL INPUT OUTPUT VISUALIZATION; do
    value=`eval echo "\\$${class}_PLUGINS"`
    if test "x${value}" = "x"; then
       eval ${class}_PLUGINS="\$\(ALL_PLUGINS\)"
    else
       value=`echo ${value} | sed -e 's/,/ /g'`
       eval ${class}_PLUGINS="\${value}"
    fi
done

AC_SUBST([EFFECT_PLUGINS])
AC_SUBST([GENERAL_PLUGINS])
AC_SUBST([INPUT_PLUGINS])
AC_SUBST([OUTPUT_PLUGINS])
AC_SUBST([VISUALIZATION_PLUGINS])

dnl ***
dnl *** x86 SIMD(3DNow!/MMX) instructions support
dnl ***
AC_ARG_ENABLE([simd],
	[  --enable-simd           build with x86 SIMD(3DNow!/MMX) instructions support (default=no)],
	[USE_SIMD=$enableval],[USE_SIMD=no])
if test "x$USE_SIMD" = "xyes"; then
	AC_DEFINE([USE_SIMD],,[Define if building with ia32 SIMD support])
fi
AM_CONDITIONAL([USE_SIMD],[test "x$USE_SIMD" = "xyes"])

dnl ***
dnl *** IPv6 support
dnl ***
AC_ARG_ENABLE([ipv6],
	[  --enable-ipv6           enable IPv6 support (default=no)],
	[enable_ipv6=$enableval], [enable_ipv6=no])
if test "x$enable_ipv6" = "xyes"; then
	AC_DEFINE([USE_IPV6],, [Define if building with IPv6 support])
fi

AC_ARG_ENABLE([oss], AS_HELP_STRING([--disable-oss], [disable OSS output]),
    [have_oss=$enableval], [have_oss=yes])
AS_IF([test "x$have_oss" = xauto], [
    AC_CHECK_HEADERS([sys/soundcard.h machine/soundcard.h], [have_oss=yes; break])
])
AS_IF([test "x$have_oss" = xyes], [
    AC_DEFINE([HAVE_OSS], [1], [Build the OSS output plugin])
], [have_oss=no])
AM_CONDITIONAL([HAVE_OSS], [test "x$have_oss" = xyes])

dnl ***
dnl *** FreeBSD newpcm driver detection
dnl ***
AC_CACHE_CHECK([for FreeBSD newpcm driver], [xmms_cv_newpcm_driver],[
  if test -r "/dev/sndstat"; then
    grep 'newpcm' /dev/sndstat 2>/dev/null 1>/dev/null
    if test "x$?" = "x0"; then
      xmms_cv_newpcm_driver="yes"
    else
      xmms_cv_newpcm_driver="no"
    fi
  else
    xmms_cv_newpcm_driver="no"
  fi
])
if test "x$xmms_cv_newpcm_driver" = "xyes"; then
	AC_DEFINE([HAVE_NEWPCM], [1], [Define if you have the FreeBSD newpcm driver])
fi

AC_CHECK_HEADERS([linux/cdrom.h sys/cdrio.h sys/cdio.h linux/joystick.h
                  unistd.h fcntl.h sys/ioctl.h fnmatch.h limits.h sched.h
                  sys/sched.h wchar.h fts.h sys/time.h])
AC_CHECK_FUNCS([mkdtemp getmntinfo sched_get_priority_max sched_setscheduler nanosleep srandomdev])
AC_CHECK_TYPES([socklen_t], [],
    [AC_DEFINE([socklen_t], [int], [Fallback socket length type])],
    [[#include <sys/types.h>
      #include <sys/socket.h>]])
AC_CHECK_DECL([CODESET],
    [AC_DEFINE([HAVE_CODESET], [1], [Have nl_langinfo(CODESET)])], [],
    [[#include <langinfo.h>]])

if test "x${ac_cv_header_linux_cdrom_h}" = "xyes" || test "x${ac_cv_header_sys_cdio_h}" = "xyes"
then
    case "$host" in
	*-*-sunos* | *-*-solaris* | *-*-linux*)
	    AC_DEFINE([XMMS_CDROM_SOLARIS],, [Define if cdrom access is in Solaris style])
	;;
	*-*-freebsd*)
	    AC_DEFINE([XMMS_CDROM_BSD],, [Define if cdrom access is in BSD style])
	;;
	*-*-netbsd* | *-*-openbsd*)
	    AC_DEFINE([XMMS_CDROM_BSD],, [Define if cdrom access is in BSD style])
	    AC_DEFINE([XMMS_CDROM_BSD_NETBSD],, [Define if cdrom access uses NetBSD variant])
	;;
	*-*darwin*)
	    AC_DEFINE([XMMS_CDROM_BSD],, [Define if cdrom access is in BSD style])
	    AC_DEFINE([XMMS_CDROM_BSD_DARWIN],, [Define if cdrom access uses Darwin variant])
	;;
    esac
fi

AM_CONDITIONAL([HAVE_CDROM],
[test "x${ac_cv_header_linux_cdrom_h}" = "xyes" || test "x${ac_cv_header_sys_cdio_h}" = "xyes"])
AM_CONDITIONAL([HAVE_LINUX_JOYSTICK],[test "x${ac_cv_header_linux_joystick_h}" = "xyes"])

AC_MSG_CHECKING([if __ELF__ is defined])
AC_COMPILE_IFELSE([AC_LANG_SOURCE([[
#ifndef __ELF__
#error Not ELF
#endif
]])], [is_elf=yes], [is_elf=no])
AC_MSG_RESULT([${is_elf}])

have_solaris=no
have_sun=no
ARCH_DEFINES=""
case "$host" in
	*-*-openbsd* | *-*-netbsd*)
		have_sun=yes
		if test "x${is_elf}" = "xno"
		then
			AC_DEFINE([SYMBOL_PREFIX], "_", [Define to symbol prefix, if any])
		fi
	;;
	*-*-darwin*)
		AC_DEFINE([SYMBOL_PREFIX], "_", [Define to symbol prefix, if any])
	;;
	*-hpux-*)
		ARCH_DEFINES="-DHPUX"
	;;
	*-*-solaris* | *-*-sunos*)
		have_solaris=yes
	;;
esac

arch_type=other
x86_asm=no
case "$host" in
	i386-*-* | i486-*-* | i586-*-* | i686-*-* | i86pc-*-*)
		arch_type=ix86
		case "$host" in
		        *-*-netbsd* | *-*openbsd*)
			;;
			*)
				ARCH_DEFINES="-DI386_ASSEM"
				x86_asm=yes
			;;
		esac
	;;
esac

AC_SUBST([ARCH_DEFINES])
AM_CONDITIONAL([ARCH_X86], [test "x$arch_type" = "xix86"])
AM_CONDITIONAL([USE_X86ASM], [test "x$x86_asm" = "xyes"])
AM_CONDITIONAL([HAVE_SOLARIS], [test "x$have_solaris" = "xyes"])
AM_CONDITIONAL([HAVE_SUN], [test "x$have_sun" = "xyes"])

plugindir=$libdir/xmms
AC_SUBST([plugindir])

if test "x$enable_one_plugin_dir" = "xyes"; then
  pluginsubs="\\\"Plugins\\\""
  INPUT_PLUGIN_DIR=Plugins
  OUTPUT_PLUGIN_DIR=Plugins
  EFFECT_PLUGIN_DIR=Plugins
  GENERAL_PLUGIN_DIR=Plugins
  VISUALIZATION_PLUGIN_DIR=Plugins
else
  pluginsubs="\\\"Output\\\",\\\"Input\\\",\\\"Effect\\\",\\\"General\\\",\\\"Visualization\\\""
  INPUT_PLUGIN_DIR=Input
  OUTPUT_PLUGIN_DIR=Output
  EFFECT_PLUGIN_DIR=Effect
  GENERAL_PLUGIN_DIR=General
  VISUALIZATION_PLUGIN_DIR=Visualization
fi

AC_SUBST([INPUT_PLUGIN_DIR])
AC_SUBST([OUTPUT_PLUGIN_DIR])
AC_SUBST([EFFECT_PLUGIN_DIR])
AC_SUBST([GENERAL_PLUGIN_DIR])
AC_SUBST([VISUALIZATION_PLUGIN_DIR])
AC_SUBST([pluginsubs])

XMMS_DEFINES="-DDATA_DIR=\\\"$datadir/xmms\\\" -DPLUGIN_DIR=\\\"$plugindir\\\" -DPLUGINSUBS=$pluginsubs -DLOCALEDIR=\\\"$localedir\\\""

if test "x$enable_user_plugin_dir" = "xno"; then
	AC_DEFINE(DISABLE_USER_PLUGIN_DIR,, [Define to disable per user plugin directory])
fi

AC_SUBST([XMMS_DEFINES])

PLUGIN_LDFLAGS='-shared -module -avoid-version -export-symbols-regex "get_.plugin_info"'
AC_SUBST([PLUGIN_LDFLAGS])

AC_CONFIG_FILES([
Makefile
libxmms/Makefile
wmxmms.1
xmms.spec
xmms/Makefile
xmms/defskin/Makefile
Output/Makefile
Output/OSS/Makefile
Output/esd/Makefile
Output/disk_writer/Makefile
Output/solaris/Makefile
Output/sun/Makefile
Output/alsa/Makefile
Input/Makefile
Input/wav/Makefile
Input/mpg123/Makefile
Input/mikmod/Makefile
Input/cdaudio/Makefile
Input/tonegen/Makefile
Input/vorbis/Makefile
Input/flac/Makefile
Input/mp4/Makefile
Effect/Makefile
Effect/voice/Makefile
Effect/echo_plugin/Makefile
Effect/stereo_plugin/Makefile
General/Makefile
General/ir/Makefile
General/joystick/Makefile
General/song_change/Makefile
Visualization/Makefile
Visualization/blur_scope/Makefile
Visualization/sanalyzer/Makefile
Visualization/opengl_spectrum/Makefile
Visualization/vumeter/Makefile
wmxmms/Makefile
po/Makefile.in
])
AC_CONFIG_FILES([xmms-config], [chmod +x xmms-config])
AC_OUTPUT

echo "Configuration:"
echo "  Install path:               ${prefix}"

echo "  Build OSS plugin:           $have_oss"
echo "  Build esd plugin:           $have_esd"
echo "  Build Solaris plugin:       $have_solaris"
echo "  Build BSD Sun plugin:       $have_sun"
echo "  Build ALSA plugin:          $have_alsa"
echo "  Build mikmod plugin:        $have_mikmod"
echo "  Build Ogg Vorbis plugin:    $have_vorbis"
echo "  Build flac plugin:          $have_flac"
echo "  Build mp4 plugin:           $have_mp4"
echo "  Build vumeter plugin:       $have_vumeter"
echo "  Build OpenGL plugins:       $have_opengl"
echo "  Use one plugin dir:         $enable_one_plugin_dir"
echo "  Allow user plugin dir:      $enable_user_plugin_dir"
