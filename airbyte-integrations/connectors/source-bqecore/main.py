#
# Copyright (c) 2023 Airbyte, Inc., all rights reserved.
#


import sys

from airbyte_cdk.entrypoint import launch
from source_bqecore import SourceBqecore

if __name__ == "__main__":
    source = SourceBqecore()
    launch(source, sys.argv[1:])
