# GREEN_BACKEND

STEP-BY-STEP GUIDE

Create New Folder in D:
    HuggingFace_Cache

Edit System Environments:
    User Variables:
        Path:
            New:
                C:\Users\<Your_Username>\AppData\Local\Packages\PythonSoftwareFoundation.Python.3.11_qbz5n2kfra8p0\LocalCache\local-packages\Python311\Scripts
        New:
            Variable name:
                HF_HOME
            Variable value:
                D:\HuggingFace_Cache
        New:
            Variable name:
                TRANSFORMERS_CACHE
            Variable value:
                D:\HuggingFace_Cache

Websites:
    Go to:
        https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
        request access
    Go to:
        https://www.llama.com/llama-downloads/
        request access

Verify your email

Install VSCode Extensions:
    Python
    Python for VSCode
    Python Extension Pack

//Enable big packages installation to bypass path length errors MAX 260
Open on windows:
    Windows + R
    Type:
        regedit
    Find:
        HKEY_LOCAL_MACHINE ->
        SYSTEM ->
        CurrentControlSet ->
        Control ->
        FileSystem ->
        LongPathsEnabled:
            Modify to 1
            Restart PC

Run on terminal:
    python -m venv venv
    venv\Scripts\activate
    python -m pip install -r requirements.txt

Ctrl + Shift + p:
    >Python: Select Interpreter (Choose the one with venv)

Run on terminal:
    uvicorn server:app --host 0.0.0.0 --port 8000

Then visit:
    http://127.0.0.1:8000/