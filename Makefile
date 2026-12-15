CC = gcc
PYTHON = python
NODE = node
CFLAGS = -std=c17 -Wall -Wextra -Wpedantic -Werror -finput-charset=UTF-8 -fexec-charset=UTF-8
export CC NODE CFLAGS
SHELL := cmd.exe
.SHELLFLAGS := /d /c
.DEFAULT_GOAL := all
.PHONY: all build strings regex web check clean

all:
	"$(PYTHON)" tools/run_lab.py all

build:
	"$(PYTHON)" tools/run_lab.py build

strings:
	"$(PYTHON)" tools/run_lab.py strings

regex:
	"$(PYTHON)" tools/run_lab.py regex

web:
	"$(PYTHON)" tools/run_lab.py web

check:
	"$(PYTHON)" tools/run_lab.py check

clean:
	"$(PYTHON)" tools/run_lab.py clean
