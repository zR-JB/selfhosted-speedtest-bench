cH=".graph .head,.graph line.line{display:none!important}"; cZ=".horizon canvas{display:none!important}"
c(){ LF="$2" CSS="$3" one "$1" kn "" ""; }
for r in 1 2 3; do for LINK in 10000 0; do shape $LINK; unset CSS LF
one new kn "" ""
c lf32 32 ""
c lf32.nohor 32 "$cZ"
c nohor "" "$cZ"
c nohead "" "$cH"
c lf64.nohor 64 "$cZ"
c lf999.nohor 999 "$cZ"
c hide "" "body{visibility:hidden!important}"
one eager kn "KE=1" ""
[ $r = 3 ] || one ost ost "" ""
done; done
