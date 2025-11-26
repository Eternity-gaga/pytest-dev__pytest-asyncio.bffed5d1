from __future__ import annotations

import json
import sys
from importlib import metadata

from packaging.version import parse as parse_version


def main():
    """TODO: Implement this function"""
    packages = {}
    for dist in metadata.distributions():
        try:
            version = parse_version(dist.version)
            packages[dist.name] = str(version)
        except:
            continue
    
    print(json.dumps(packages, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
