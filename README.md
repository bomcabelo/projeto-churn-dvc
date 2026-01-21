# projeto-churn-dvc

Pipeline de Machine Learning com **DVC + Git** para um dataset de churn.

## Estrutura do projeto

- `data/raw/churn.csv` → dado bruto (rastreamento via **DVC**, não vai para o Git)
- `data/raw/churn.csv.dvc` → metadados do DVC (vai para o Git)
- `data/processed/train.csv` e `data/processed/test.csv` → gerados pelo stage `prepare`
- `models/model.pkl` → gerado pelo stage `train`
- `metrics.json` → métricas (DVC metrics)
- `dvc.yaml` / `dvc.lock` → pipeline e lock

## Como rodar localmente (Windows)

### 1) Criar e ativar ambiente
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
