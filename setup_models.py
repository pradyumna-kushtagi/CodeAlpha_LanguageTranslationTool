import argostranslate.package as package

# Language codes to install. English is always included.
# Each language adds two models (to and from English), roughly 50-100 MB each.
# Any pair works through English (for example Hindi to French).
LANGUAGES = ["hi", "fr", "de", "es", "ja"]


def main():
    print("Updating package index...")
    package.update_package_index()
    available = package.get_available_packages()
    installed = {(p.from_code, p.to_code) for p in package.get_installed_packages()}

    wanted = set()
    for code in LANGUAGES:
        wanted.add(("en", code))
        wanted.add((code, "en"))

    found = set()
    for pkg in available:
        key = (pkg.from_code, pkg.to_code)
        if key not in wanted:
            continue
        found.add(key)
        if key in installed:
            print(f"Already installed: {key[0]} -> {key[1]}")
            continue
        print(f"Downloading and installing: {key[0]} -> {key[1]}")
        package.install_from_path(pkg.download())

    for key in sorted(wanted - found):
        print(f"Not available: {key[0]} -> {key[1]}")

    print("Done.")


if __name__ == "__main__":
    main()