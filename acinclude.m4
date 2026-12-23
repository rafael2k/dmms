dnl XMMS_PLUGIN(option, pkg-config prefix, modules, description)
AC_DEFUN([XMMS_PLUGIN], [
    AC_ARG_ENABLE([$1], AS_HELP_STRING([--disable-$1], [disable $4 plugin]),
        [], [enable_$1=auto])
    have_$1=no
    AS_IF([test "x$enable_$1" != xno], [
        PKG_CHECK_MODULES([$2], [$3], [have_$1=yes], [
            AS_IF([test "x$enable_$1" = xyes],
                [AC_MSG_ERROR([Cannot build $4 plugin: $$2_PKG_ERRORS])])
        ])
    ])
    AM_CONDITIONAL([HAVE_]m4_toupper([$1]), [test "x$have_$1" = xyes])
])

dnl Checks whether the stack can be marked nonexecutable by passing an option
dnl to the C-compiler when acting on .s files. Appends that option to CCASFLAGS.
dnl This macro is adapted from one found in GLIBC-2.3.5.
AC_DEFUN([XMMS_AS_NOEXECSTACK],[
AC_CACHE_CHECK([whether assembler supports --noexecstack option],
xmms_cv_as_noexecstack, [dnl
  cat > conftest.c <<EOF
void foo() {}
EOF
  if AC_TRY_COMMAND([${CC} $CFLAGS $CPPFLAGS
                     -S -o conftest.s conftest.c >/dev/null]) \
     && grep -q .note.GNU-stack conftest.s 2>/dev/null \
     && AC_TRY_COMMAND([${CC} $CFLAGS $CPPFLAGS -Wa,--noexecstack
                       -c -o conftest.o conftest.s >/dev/null])
  then
    xmms_cv_as_noexecstack=yes
  else
    xmms_cv_as_noexecstack=no
  fi
  rm -f conftest*])
  if test "$xmms_cv_as_noexecstack" = yes; then
    CCASFLAGS="$CCASFLAGS -Wa,--noexecstack"
  fi
])

