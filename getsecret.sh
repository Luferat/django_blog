#!/bin/bash

clear
echo
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
echo
echo "Copie a chave acima e cole na variavel SECRET_KEY do seu .env!"
echo
read -p "Pressione ENTER para continuar..."