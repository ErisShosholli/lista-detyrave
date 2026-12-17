# Lista e Detyrave

Aplikacion i thjeshtë për menaxhimin e detyrave (to-do list), i ndërtuar me **Flask**, **HTML** dhe **CSS**.

## Kërkesat

- [Python 3.10+](https://www.python.org/downloads/)
- [Git](https://git-scm.com/downloads)

## Instalimi dhe nisja

### 1. Klono projektin

```bash
git clone https://github.com/ErisShosholli/lista-detyrave.git
cd lista-detyrave
```

### 2. Krijo mjedisin virtual (venv)

```bash
python -m venv venv
```

### 3. Aktivizo venv

**Windows (PowerShell):**

```powershell
venv\Scripts\Activate.ps1
```

**Windows (CMD):**

```cmd
venv\Scripts\activate.bat
```

**macOS / Linux:**

```bash
source venv/bin/activate
```

Kur venv është aktiv, në fillim të rreshtit në terminal shfaqet `(venv)`.

### 4. Instalo varësitë

```bash
pip install -r requirements.txt
```

### 5. Nis aplikacionin

```bash
python app.py
```

Hape aplikacionin në shfletues: **http://127.0.0.1:5000**

### 6. Ndalo aplikacionin

- Shtyp `Ctrl + C` në terminal për ta ndalur serverin.
- Shkruaj `deactivate` për të dalë nga venv.

## Probleme të zakonshme

**PowerShell: "running scripts is disabled on this system"**

Windows i bllokon skriptet si parazgjedhje. Ekzekuto këtë komandë një herë, pastaj provo përsëri hapin 3:

```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```

**`python` nuk njihet si komandë**

Provo `py` në vend të `python` (p.sh. `py -m venv venv`), ose instalo Python duke zgjedhur opsionin **"Add Python to PATH"**.

**`ModuleNotFoundError: No module named 'flask'`**

Venv nuk është aktiv. Përsërit hapin 3, pastaj hapin 4.

**Porta 5000 është e zënë**

Nis aplikacionin në një portë tjetër:

```bash
flask --app app run --port 5001
```
