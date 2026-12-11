<?php
declare(strict_types=1);
// T05.8B reference, not production code. Requires 64-bit PHP, hash and JSON.
const M = 4294967296;
const CODE = '/\A[A-Za-z][A-Za-z0-9_-]*\z/D';
function coord(string $s): string {
    if (!preg_match('/\A(?:0|-?[1-9][0-9]*)\z/D',$s) || (string)(int)$s !== $s) throw new InvalidArgumentException('coordinate');
    return $s;
}
function keyBytes(string $s,int $n): string {
    if(strlen($s)!==2*$n || !preg_match('/\A[0-9a-f]+\z/D',$s)) throw new InvalidArgumentException('key');
    return hex2bin($s);
}
function nodeSeed(string $master,string $x,string $y): string {
    coord($x);coord($y);
    return bin2hex(substr(hash_hmac('sha256',"void-node-v1|$x|$y",keyBytes($master,32),true),0,16));
}
function raw32(string $seed,string $scope,int $counter): int {
    if(strlen($scope)>256 || !preg_match('/\A(?:[A-Za-z][A-Za-z0-9_-]*|0|[1-9][0-9]*)(?:\.(?:[A-Za-z][A-Za-z0-9_-]*|0|[1-9][0-9]*))*\z/D',$scope))throw new InvalidArgumentException('scope');
    if($counter<0||$counter>=M)throw new InvalidArgumentException('counter');
    return unpack('N',substr(hash_hmac('sha256',"void-rng-v1|$scope|$counter",keyBytes($seed,16),true),0,4))[1];
}
function below(string $seed,string $scope,int $n): array {
    if($n<1||$n>M)throw new InvalidArgumentException('bound');
    $limit=M-M%$n;
    for($counter=0;$counter<M;$counter++){ $x=raw32($seed,$scope,$counter); if($x<$limit)return ['value'=>$x%$n,'counter'=>$counter,'raw'=>$x]; }
    throw new RuntimeException('counter exhausted');
}
function integer(string $seed,string $scope,int $lo,int $hi): int {
    if($hi<$lo || ($lo<=PHP_INT_MAX-(M-1) && $hi>$lo+(M-1)))throw new InvalidArgumentException('interval');
    return $lo+below($seed,$scope,$hi-$lo+1)['value'];
}
function weighted(string $seed,string $scope,array $entries): string {
    $seen=[];$total=0;
    foreach($entries as [$c,$w]){
        if(!is_string($c)||!preg_match(CODE,$c)||isset($seen[$c])||!is_int($w)||$w<0||$w>M)throw new InvalidArgumentException('weights');
        $seen[$c]=true;$total+=$w;if($total>M)throw new InvalidArgumentException('sum');
    }
    if($total===0)throw new InvalidArgumentException('sum');
    usort($entries,fn($a,$b)=>strcmp($a[0],$b[0]));$r=below($seed,$scope,$total)['value'];
    foreach($entries as [$c,$w]){if($r<$w)return $c;$r-=$w;}throw new LogicException('unreachable');
}
function shuffleCodes(string $seed,string $scope,array $items): array {
    keyBytes($seed,16);if(strlen($scope)>256 || !preg_match('/\A(?:[A-Za-z][A-Za-z0-9_-]*|0|[1-9][0-9]*)(?:\.(?:[A-Za-z][A-Za-z0-9_-]*|0|[1-9][0-9]*))*\z/D',$scope))throw new InvalidArgumentException('scope');
    $seen=[];foreach($items as $c){if(!is_string($c)||!preg_match(CODE,$c)||isset($seen[$c]))throw new InvalidArgumentException('items');$seen[$c]=true;}
    sort($items,SORT_STRING);for($i=count($items)-1;$i>0;$i--){$j=below($seed,"$scope.$i",$i+1)['value'];[$items[$i],$items[$j]]=[$items[$j],$items[$i]];}return $items;
}
// Tiny nonnegative decimal arithmetic, only for independent reference vectors.
function norm(string $a):string{return ltrim($a,'0')?:'0';}
function cmp(string $a,string $b):int{return strlen($a)<=>strlen($b) ?: strcmp($a,$b);}
function add(string $a,string $b):string{$i=strlen($a)-1;$j=strlen($b)-1;$carry=0;$r='';while($i>=0||$j>=0||$carry){$v=($i>=0?(int)$a[$i--]:0)+($j>=0?(int)$b[$j--]:0)+$carry;$r.=strval($v%10);$carry=intdiv($v,10);}return norm(strrev($r));}
function sub(string $a,string $b):string{if(cmp($a,$b)<0)throw new LogicException('negative');$i=strlen($a)-1;$j=strlen($b)-1;$borrow=0;$r='';while($i>=0){$v=(int)$a[$i--]-($j>=0?(int)$b[$j--]:0)-$borrow;$borrow=$v<0?1:0;$r.=strval($v+10*$borrow);}return norm(strrev($r));}
function mul(string $a,string $b):string{if($a==='0'||$b==='0')return '0';$n=strlen($a);$m=strlen($b);$r=array_fill(0,$n+$m,0);for($i=$n-1;$i>=0;$i--)for($j=$m-1;$j>=0;$j--)$r[$i+$j+1]+=(int)$a[$i]*(int)$b[$j];for($i=count($r)-1;$i>0;$i--){$r[$i-1]+=intdiv($r[$i],10);$r[$i]%=10;}return norm(implode('',$r));}
function half(string $a):string{$r='';$c=0;foreach(str_split($a) as $d){$v=10*$c+(int)$d;$r.=strval(intdiv($v,2));$c=$v%2;}return norm($r);}
function sqrtFloor(string $n):string{$lo='0';$hi='1'.str_repeat('0',intdiv(strlen($n)+1,2));while(cmp(sub($hi,$lo),'1')>0){$mid=half(add($lo,$hi));if(cmp(mul($mid,$mid),$n)<=0)$lo=$mid;else $hi=$mid;}return $lo;}
function absDiff(string $a,string $b):string{$an=$a[0]==='-';$bn=$b[0]==='-';$a=ltrim($a,'-');$b=ltrim($b,'-');return $an!==$bn?add($a,$b):(cmp($a,$b)>=0?sub($a,$b):sub($b,$a));}
function powInt(string $a,int $n):string{$r='1';for($i=0;$i<$n;$i++)$r=mul($r,$a);return $r;}
function divRem(string $a,string $b):array{if($b==='0')throw new LogicException('zero division');$q='';$r='0';foreach(str_split($a) as $digit){$r=norm($r.$digit);$d=0;while(cmp($r,$b)>=0){$r=sub($r,$b);$d++;}$q.=(string)$d;}return [norm($q),$r];}
function gcdBig(string $a,string $b):string{while($b!=='0'){[$q,$r]=divRem($a,$b);$a=$b;$b=$r;}return $a;}
function decimalWeights(array $entries):array{
    if(!$entries)throw new InvalidArgumentException('entries');$products=[];$max=0;
    foreach($entries as [$c,$factors]){if(!is_string($c)||!preg_match(CODE,$c)||isset($products[$c])||count($factors)<1||count($factors)>4)throw new InvalidArgumentException('factors');$p='1';foreach($factors as $f){if(!is_string($f)||!preg_match('/\A(?:0|[1-9][0-9]{0,5})(?:\.[0-9]{1,6})?\z/D',$f))throw new InvalidArgumentException('decimal');[$a,$b]=array_pad(explode('.',$f,2),2,'');$p=mul($p,norm($a.str_pad($b,6,'0')));}$n=count($factors);$products[$c]=[$p,$n];$max=max($max,$n);}
    $nums=[];$g='0';foreach($products as $c=>[$p,$n]){$nums[$c]=norm($p.str_repeat('0',6*($max-$n)));$g=gcdBig($g,$nums[$c]);}if($g==='0')throw new InvalidArgumentException('sum');
    $result=[];$sum=0;foreach($nums as $c=>$p){[$q,$r]=divRem($p,$g);if(cmp($q,(string)M)>0)throw new InvalidArgumentException('sum');$sum+=(int)$q;if($sum>M)throw new InvalidArgumentException('sum');$result[$c]=(int)$q;}ksort($result,SORT_STRING);return $result;
}
function influence(string $x,string $y,int $smoothing=60000,int $exponent=2):array{
    coord($x);coord($y);if($smoothing<1||$smoothing>1000000000||$exponent<1||$exponent>4)throw new InvalidArgumentException('profile');
    $homes=['humans'=>[0,0],'nexari'=>[400,0],'varkhan'=>[680,460],'aqualis'=>[480,800],'elyth'=>[-60,800],'kryon'=>[-260,460]];$ds=[];$min=null;
    foreach($homes as $c=>[$hx,$hy]){$dx=absDiff($x,(string)$hx);$dy=absDiff($y,(string)$hy);$d=add(sqrtFloor(mul(add(mul($dx,$dx),mul($dy,$dy)),'1000000')),(string)$smoothing);$ds[$c]=$d;if($min===null||cmp($d,$min)<0)$min=$d;}
    $a=mul(powInt($min,$exponent),'2000000');$out=[];
    foreach($ds as $c=>$d){$b=powInt($d,$exponent);$lo=0;$hi=1000001;while($hi-$lo>1){$mid=intdiv($lo+$hi,2);if(cmp($a,mul((string)(2*$mid-1),$b))>=0)$lo=$mid;else $hi=$mid;}$out[$c]=max(1,$lo);}ksort($out,SORT_STRING);return $out;
}
function evaluate(array $v):mixed{return match($v['op']){
    'node'=>nodeSeed($v['master'],$v['x'],$v['y']), 'raw'=>raw32($v['seed'],$v['scope'],$v['counter']), 'below'=>below($v['seed'],$v['scope'],$v['n']), 'int'=>(string)integer($v['seed'],$v['scope'],(int)coord($v['lo']),(int)coord($v['hi'])), 'weighted'=>weighted($v['seed'],$v['scope'],$v['entries']), 'shuffle'=>shuffleCodes($v['seed'],$v['scope'],$v['items']), 'decimal_weights'=>decimalWeights($v['entries']), 'influence'=>influence($v['x'],$v['y'],$v['smoothing']??60000,$v['exponent']??2), default=>throw new InvalidArgumentException('op')};}
if(realpath($_SERVER['SCRIPT_FILENAME'])===__FILE__){if(PHP_INT_SIZE!==8)throw new RuntimeException('64-bit PHP required');$data=json_decode(file_get_contents($argv[1]??__DIR__.'/vectors.json'),true,512,JSON_THROW_ON_ERROR);$results=[];foreach($data['vectors'] as $v){try{$r=evaluate($v);}catch(InvalidArgumentException|TypeError $e){$r=['error'=>true];}if($r!==$v['expected'])throw new RuntimeException($v['name'].' '.json_encode($r).' != '.json_encode($v['expected']));$results[]=$r;}echo json_encode($results,JSON_UNESCAPED_SLASHES|JSON_THROW_ON_ERROR).PHP_EOL;}
