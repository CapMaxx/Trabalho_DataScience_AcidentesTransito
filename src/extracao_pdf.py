import pdfplumber
import pandas as pd

# =====================================
# Caminhos
# =====================================
CAMINHO_PDF = "../dados/pdf/relatorio.pdf"
SAIDA_CSV = "../dados/pdf/relatorio_extraido.csv"

# =====================================
# Extração do PDF (Modo Texto)
# =====================================
print("Abrindo PDF...")
dados_brutos = []

with pdfplumber.open(CAMINHO_PDF) as pdf:
    print(f"Total de páginas: {len(pdf.pages)}")

    for numero_pagina, pagina in enumerate(pdf.pages):
        print(f"Lendo página {numero_pagina + 1}...")
        
        # Utilizamos extract_text() em vez de extract_table()
        texto = pagina.extract_text()
        
        if texto:
            # Quebramos o texto da página em linhas
            linhas = texto.split('\n')
            
            for linha in linhas:
                # Ignora linhas completamente vazias
                if linha.strip():
                    dados_brutos.append({
                        "Pagina": numero_pagina + 1,
                        "Conteudo_Original": linha.strip()
                    })

# =====================================
# Criar DataFrame e Exportar
# =====================================
if dados_brutos:
    df = pd.DataFrame(dados_brutos)
    
    print("\nAmostra dos dados extraídos:")
    print(df.head(10))

    # Exportando para CSV
    df.to_csv(
    SAIDA_CSV,
    index=False,
    encoding="utf-8-sig"
)
    print(f"\nExtração concluída! O texto estruturado foi salvo em: {SAIDA_CSV}")
else:
    print("Nenhum dado pôde ser extraído do PDF.")