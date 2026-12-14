#!/bin/sh
set -eu
umask 077
cd "$TRIM_APPDEST"
v="$TRIM_PKGVAR"
r="$v/runtime"
alive(){
 test -s "$v/pid" && grep -Fq "$TRIM_APPDEST/server.py" "/proc/$(cat "$v/pid")/cmdline" 2>/dev/null
}
case "$1" in
setup)
 mkdir -p "$v"
 if test -f "$r/.manifest" && cmp -s native.sha256 "$r/.manifest"; then exit 0; fi
 sha256sum -c native.sha256
 mkdir -p "$v/staging.$$"
 tar --no-same-owner -xzf native.tar.gz -C "$v/staging.$$"
 stage="$v/staging.$$"
 tar --no-same-owner -xzf extra.tar.gz -C "$stage"
 for binary in "$stage"/basalt/*/bin/basalt* "$stage"/ada/*/bin/basalt*; do
   "$stage/usr/bin/patchelf" --set-interpreter "$r/abi/usr/lib/x86_64-linux-gnu/ld-linux-x86-64.so.2" --set-rpath "$r/abi/usr/lib/x86_64-linux-gnu:$r/libs/nvidia/cu13/lib" --force-rpath "$binary"
 done
 cp native.sha256 "$stage/.manifest"
 test ! -e "$r"  || mv "$r" "$v/previous.$$"
 mv "$v/staging.$$" "$r"
 ;;
status) alive && exit 0 || exit 3;;
stop)
 if alive; then
 kill "$(cat "$v/pid")"
 for i in $(seq 1 40); do alive || exit 0; sleep 1; done
 exit 1
 fi;;
configure)
 if alive; then /bin/sh main.sh stop; exec /bin/sh main.sh start; fi;;
start)
 alive && exit 0
 export PYTHONPATH="$r/libs"
 nohup "$r/python/bin/python3" "$TRIM_APPDEST/server.py" >>"$v/service.log" 2>&1 </dev/null &
 echo $! > "$v/pid"
 for i in $(seq 1 60); do sleep .1; kill -0 "$!" || exit 1; if test -S app.sock && alive; then exit 0; fi; sleep .2; done
 exit 1;;
*) exit 1;;
esac
