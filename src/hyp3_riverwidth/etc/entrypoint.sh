#!/bin/bash --login
set -e
conda activate hyp3-riverwidth
exec python -um hyp3_riverwidth "$@"
