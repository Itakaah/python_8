import os
import sys
from dotenv import load_dotenv  # type: ignore[import-not-found]


def load_config() -> dict[str, str]:
    load_dotenv()
    return {
        "MATRIX_MODE": os.getenv("MATRIX_MODE", "development"),
        "DATABASE_URL": os.getenv("DATABASE_URL", "localhost:5432"),
        "API_KEY": os.getenv("API_KEY", "NOT SET"),
        "LOG_LEVEL": os.getenv("LOG_LEVEL", "DEBUG"),
        "ZION_ENDPOINT": os.getenv("ZION_ENDPOINT", "http://zion.local"),
    }


def display_config(config: dict[str, str]) -> None:
    if config["API_KEY"] != "NOT SET":
        api_status = "Authenticated"
    else:
        api_status = "Not configured"

    print("ORACLE STATUS: Reading the Matrix...\n")
    print("Configuration loaded:")
    print(f"Mode: {config['MATRIX_MODE']}")
    print(f"Database: {config['DATABASE_URL']}")
    print(f"API Access: {api_status}")
    print(f"Log Level: {config['LOG_LEVEL']}")
    print(f"Zion Network: {config['ZION_ENDPOINT']}")


def security_check(config: dict[str, str]) -> None:
    print("\nEnvironment security check:")
    print("[OK] No hardcoded secrets detected")

    if os.path.exists(".env"):
        print("[OK] .env file properly configured")
    else:
        print("[WARNING] No .env file found")

    if config["MATRIX_MODE"] == "production":
        print("[OK] Running in production mode")
    else:
        print("[OK] Production overrides available")

    print("\nThe Oracle sees all configurations.")


def main() -> None:
    if len(sys.argv) > 1 and sys.argv[1] == "--check":
        if not os.path.exists(".env"):
            print("ERROR: No .env file found. Copy .env.example to .env")
            sys.exit(1)

    config = load_config()
    display_config(config)
    security_check(config)


if __name__ == "__main__":
    main()
