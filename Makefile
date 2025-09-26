SHELL := /bin/zsh
.SHELLFLAGS := -c

up:
	source ~/.zshrc && workon erb && \
	python manage.py runserver

static:
	python manage.py collectstatic
