import os


def list_directory(path, depth=0):
    indent = "  " * depth
    try:
        entries = sorted(os.listdir(path))
    except PermissionError:
        print(f"{indent}[acesso negado]")
        return

    for entry in entries:
        full_path = os.path.join(path, entry)
        if os.path.isdir(full_path):
            print(f"{indent}[{entry}/]")
            list_directory(full_path, depth + 1)
        else:
            print(f"{indent}{entry}")


if __name__ == "__main__":
    import sys

    root = sys.argv[1] if len(sys.argv) > 1 else "."
    print(f"Estrutura de: {os.path.abspath(root)}\n")
    list_directory(root)
