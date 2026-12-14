#!/bin/bash

clear

echo "====================================="
echo "    ATENCAO! OPERACAO DESTRUTIVA!"
echo "====================================="
echo
echo "Isso ira apagar:"
echo
echo " - O banco de dados db.sqlite3"
echo " - As migrations numeradas do app blog"
echo

read -p "Deseja continuar? (sim/nao): " CONFIRMA

if [[ "${CONFIRMA,,}" == "sim" ]]; then
    echo
    echo "Confirmado!"
else
    echo
    echo "Operacao cancelada!"
    exit 0
fi

# Garante que o script sera executado
# a partir do diretorio onde ele esta salvo.
cd "$(dirname "$0")" || exit 1

echo
echo "Apagando banco de dados..."

rm -f db.sqlite3

echo "Apagado!"

echo
echo "Limpando migrations..."

for N in {0..9}; do
    rm -f blog/migrations/${N}*.py
done

echo "Limpeza concluida!"

echo
echo "Restaurando banco de dados fake..."

python manage.py makemigrations || exit 1
python manage.py migrate || exit 1
python manage.py populate || exit 1
python manage.py setup_groups || exit 1
python manage.py collectstatic || exit 1

echo
echo "Feito! Testa!"
