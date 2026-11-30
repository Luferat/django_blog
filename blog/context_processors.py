# blog\context_processors.py

# Todas as chaves declaradas aqui são contextos globais para todos os templates.

def site_globals(request):
    return {
        'ownername': 'Joca da Silva',   # ← Nome do proprietário(a) do site
        'show_aside': True,             # ← Se `False`, `<aside>` é ocultado
    }