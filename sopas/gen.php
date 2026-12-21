<?php
class JGS_Azar { private $s;
 function __construct($x){$this->s=(crc32($x)&0x7fffffff)?:1;}
 function n($m){$this->s=($this->s*48271)%2147483647;return $this->s%$m;}
 function mezclar($a){$a=array_values($a);for($i=count($a)-1;$i>0;$i--){$j=$this->n($i+1);list($a[$i],$a[$j])=array($a[$j],$a[$i]);}return $a;}}
function jgs_normalizar($p){$p=mb_strtoupper($p,'UTF-8');$p=strtr($p,array('Á'=>'A','É'=>'E','Í'=>'I','Ó'=>'O','Ú'=>'U','Ü'=>'U'));return preg_replace('/[^A-ZÑ0-9]/u','',$p);}
function jgs_al_reves($t){return implode('',array_reverse(mb_str_split($t)));}
function jgs_elegir($conf,$azar){$n=max(4,count($conf['palabras']));$pool=$azar->mezclar($conf['palabras']);$sel=array();
 foreach($pool as $p){$t=jgs_normalizar($p);if(''===$t||count($sel)>=$n)continue;$r=jgs_al_reves($t);
  foreach($sel as $o=>$x){$o=(string)$o;if(false!==strpos($o,$t)||false!==strpos($o,$r)||false!==strpos($t,$o)||false!==strpos($r,$o))continue 2;}
  $sel[$t]=$p;}return $sel;}
function jgs_lineas($g){$h=count($g);$l=array();
 for($i=0;$i<$h;$i++){$l['f'.$i]=implode('',$g[$i]);$l['c'.$i]=implode('',array_column($g,$i));}
 for($f=0;$f<$h;$f++)for($c=0;$c<$h;$c++){$a='a'.($f-$c);$b='b'.($f+$c);$l[$a]=($l[$a]??'').$g[$f][$c];$l[$b]=($l[$b]??'').$g[$f][$c];}
 $t=implode('|',$l);return $t.'|'.jgs_al_reves($t);}
function jgs_armar($conf,$nivel,$semilla){$mejor=null;
 for($i=0;$i<12;$i++){$s=jgs_intento($conf,$nivel,$semilla.($i?'|r'.$i:''));if($s&&(!$mejor||$s['fallos']<$mejor['fallos']))$mejor=$s;if($mejor&&0===$mejor['fallos'])break;}return $mejor;}
function jgs_intento($conf,$nivel,$semilla){$azar=new JGS_Azar($semilla);$sel=jgs_elegir($conf,$azar);$textos=array_map('strval',array_keys($sel));
 usort($textos,function($a,$b){return mb_strlen($b)<=>mb_strlen($a)?:strcmp($a,$b);});
 $dirs=array(array(0,1),array(1,0));if('facil'!==$nivel)$dirs=array_merge($dirs,array(array(1,1),array(-1,1)));
 if('dificil'===$nivel)$dirs=array_merge($dirs,array(array(0,-1),array(-1,0),array(-1,-1),array(1,-1)));
 $lado=max((int)($conf['lado']??14),mb_strlen($textos[0]));$g=null;
 for($vuelta=0;$vuelta<80&&!$g;$vuelta++){if($vuelta&&0===$vuelta%20)$lado++;$g=array_fill(0,$lado,array_fill(0,$lado,''));
  foreach($textos as $t){$ls=mb_str_split($t);$n=count($ls)-1;$ok=false;
   for($i=0;$i<250&&!$ok;$i++){list($df,$dc)=$dirs[$azar->n(count($dirs))];$f=$azar->n($lado);$c=$azar->n($lado);$ff=$f+$df*$n;$cf=$c+$dc*$n;
    if($ff<0||$cf<0||$ff>=$lado||$cf>=$lado)continue;$ok=true;
    foreach($ls as $k=>$x){$y=$g[$f+$df*$k][$c+$dc*$k];if(''!==$y&&$y!==$x){$ok=false;break;}}
    if($ok)foreach($ls as $k=>$x)$g[$f+$df*$k][$c+$dc*$k]=$x;}
   if(!$ok){$g=null;break;}}}
 if(!$g)return null;
 $abc=mb_str_split('AAAAAAAAAAAAEEEEEEEEEEEEOOOOOOOOSSSSSSRRRRRRNNNNNNIIIIIIDDDDDLLLLLTTTTCCCCUUUUMMMPPPBBGGVVYQHFZJÑX');
 $feas=array('PUTA','PUTO','CULO','MIERD','PENE','COÑO','TETA','VERGA','CACA','PEDO','PIJA','JODE','MARICA','VAGINA','FOLLA','CONCHA','NAZI','SEXO','FUCK','SHIT','CUNT','DICK','PORNO','ZORRA','CHINGA','CABRON','PINCHE');
 $mejor=null;$menos=PHP_INT_MAX;
 for($v=0;$v<40&&$menos>0;$v++){$h=$g;foreach($h as $f=>$fila)foreach($fila as $c=>$x)if(''===$x)$h[$f][$c]=$abc[$azar->n(count($abc))];
  $t=jgs_lineas($h);$fallo=0;foreach($textos as $p)$fallo+=3*max(0,substr_count($t,$p)-(jgs_al_reves($p)===$p?2:1));foreach($feas as $p)$fallo+=substr_count($t,$p);
  if($fallo<$menos){$menos=$fallo;$mejor=$h;}}
 return array('grilla'=>array_map('implode',$mejor),'palabras'=>array_values($sel),'lado'=>$lado,'fallos'=>$menos);}
// uso: php gen.php archivo id nivel
preg_match('#jugamos-sopa">(.*?)</script>#s',file_get_contents($argv[1]),$m);$d=json_decode($m[1],true);
$n=$argv[3];$s=jgs_armar($d['niveles'][$n],$n,$argv[2]."|$n|1|1");$s['pedido']=$d['niveles'][$n]['lado'];echo json_encode($s,JSON_UNESCAPED_UNICODE);
