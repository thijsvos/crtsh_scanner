# crt.sh Subdomain Scanner

A robust, asynchronous Python script to discover subdomains using certificate transparency logs from `crt.sh`. This tool is designed to be fast, reliable, and easy to integrate into other security workflows.

## Features

- **Asynchronous Fetching:** Uses `aiohttp` to perform non-blocking network requests for high performance.
- **Robust Error Handling:** Implements a tenacious retry strategy with exponential backoff to handle `crt.sh` unreliability and network timeouts.
- **Clean, Structured Code:** Logic is separated into a clean, importable package (`crtsh`) with a minimal entrypoint (`main.py`).
- **Input Validation:** Ensures that the provided domain is in a valid format before making any requests.
- **Silent Mode:** A `-s` or `--silent` flag to suppress all non-essential output, making it perfect for scripting.
- **Docker Support:** Includes a `Dockerfile` for easy containerization and deployment.

## Installation

### Local Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/your-username/crtsh-scanner.git
    cd crtsh-scanner
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    python3 -m venv .venv
    source .venv/bin/activate
    ```

3.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

### Docker Installation

1.  **Build the Docker image:**
    ```bash
    docker build -t crtsh-scanner .
    ```

## Usage

### Basic Usage

To find subdomains for a single domain, simply provide the domain as an argument:

```bash
python main.py example.com
```

### Silent Mode

To get only the list of subdomains without any status messages, use the `--silent` flag. This is ideal for piping the output to other tools.

```bash
python main.py --silent example.com > subdomains.txt
```

### Docker Usage

You can run the scanner directly via the Docker container:

```bash
docker run --rm crtsh-scanner example.com
```

To run in silent mode with Docker:

```bash
docker run --rm crtsh-scanner --silent example.com
```
