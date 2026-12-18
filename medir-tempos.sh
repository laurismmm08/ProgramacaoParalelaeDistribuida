
# Vamos medir  o tempo "user" do ./mochila para 3..30 itens, capacidade 20 e gravar em tempos.csv (itens,tempo_user_s).
#Pode ficar mais automático mas ainda é possivel fazer de forma manuel


inicio=${1:-3}
fim=${2:-30}
csv="tempos.csv"

export LC_ALL=C

if [ ! -x ./mochila ]; then
  echo "Nao achei o executavel ./mochila nesta pasta. Compile antes:"
  echo "  g++ -I . mochila-exaust.cpp -o mochila"
  exit 1
fi

if [ ! -f "$csv" ]; then
  echo "itens,tempo_user_s" > "$csv"
fi

for n in $(seq "$inicio" "$fim"); do
  if grep -q "^$n," "$csv"; then
    echo "[$n itens] ja medido, pulando"
    continue
  fi
  echo "[$n itens] medindo... comecou as $(date +%H:%M:%S)"
  # TIMEFORMAT=%U faz o "time" do bash imprimir so o tempo user, em segundos
  tempo=$( { TIMEFORMAT=%U; time ./mochila "$n" 20 > /dev/null; } 2>&1 )
  echo "$n,$tempo" >> "$csv"
  echo "[$n itens] user = ${tempo}s  (gravado em $csv)"
done

echo "Pronto. Conteudo de $csv:"
cat "$csv"
