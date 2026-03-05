#!/bin/bash

pip install $(pip list --outdated | tail -n +3 | awk '{ print $1 }') --upgrade
