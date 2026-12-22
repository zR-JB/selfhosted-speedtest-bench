cZ=".horizon{display:none!important}"
c(){ LF="$3" CSS="$4" one "$1" "$2" "$5" ""; }
spin(){ SP=; for k in $1; do chrt -i 0 taskset -c $k sh -c 'while :; do :; done' & SP="$SP $!"; done; }
for r in 1 2; do for LINK in 10000 0; do shape $LINK; unset CSS LF
c new kn "" ""
c base base "" ""
c eager kn "" "" KE=1
c clock30 kn 30 ""
c still kn 1000000000 "$cZ .figure{visibility:hidden!important}"
c still.nogr kn 1000000000 "$cZ .figure,.graph{visibility:hidden!important}"
c hide kn "" "body{visibility:hidden!important}"
spin 1; c new.spin1 kn "" ""; c base.spin1 base "" ""; c eager.spin1 kn "" "" KE=1; kill $SP
spin "1 2 3"; c new.spin123 kn "" ""; kill $SP
[ $r = 2 ] || one ost ost "" ""
done; done
