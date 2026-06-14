import sys
import importlib
import importlib.util


def check_dependency(package: str) -> tuple[bool, str]:
    spec = importlib.util.find_spec(package)
    if spec is None:
        return False, "Not installed"
    module = importlib.import_module(package)
    version = getattr(module, "__version__", "unknown")
    return True, version


DESCRIPTIONS: dict[str, str] = {
    "pandas": "Data manipulation ready",
    "numpy": "Numerical computation ready",
    "matplotlib": "Visualization ready",
}


def check_all_dependencies() -> dict[str, tuple[bool, str]]:
    packages = ["pandas", "numpy", "matplotlib"]
    return {pkg: check_dependency(pkg) for pkg in packages}


def display_dependencies(deps: dict[str, tuple[bool, str]]) -> None:
    print("LOADING STATUS: Loading programs...\n")
    print("Checking dependencies:")
    all_ok = True
    for pkg, (ok, version) in deps.items():
        if ok:
            desc = DESCRIPTIONS.get(pkg, "Ready")
            print(f"[OK] {pkg} ({version}) - {desc}")
        else:
            print(f"[MISSING] {pkg} - Not installed")
            all_ok = False
    if not all_ok:
        print("\nMissing dependencies! Install them with:")
        print("  pip:    pip install -r requirements.txt")
        print("  poetry: poetry install")
        sys.exit(1)


def run_analysis() -> None:
    import numpy as np
    import pandas as pd
    import matplotlib.pyplot as plt

    print("\nAnalyzing Matrix data...")

    data = np.random.randn(1000)
    print("Processing 1000 data points...")

    df = pd.DataFrame({"matrix_signal": data})
    mean = df["matrix_signal"].mean()
    std = df["matrix_signal"].std()
    print(f"Mean: {mean:.4f} | Std: {std:.4f}")

    print("Generating visualization...")
    plt.figure(figsize=(10, 5))
    plt.plot(df["matrix_signal"], color="green", alpha=0.7, linewidth=0.8)
    plt.title("Matrix Signal Analysis")
    plt.xlabel("Data Point")
    plt.ylabel("Signal")
    plt.savefig("matrix_analysis.png")
    plt.close()

    print("\nAnalysis complete!")
    print("Results saved to: matrix_analysis.png")


if __name__ == "__main__":
    deps = check_all_dependencies()
    display_dependencies(deps)
    run_analysis()
