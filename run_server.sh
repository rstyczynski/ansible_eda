#!/bin/bash

source venv/bin/activate


brew install openjdk
brew install mvn

export JAVA_HOME=/opt/homebrew/opt/openjdk/libexec/openjdk.jdk/Contents/Home
pip install -r requirements.txt

ansible-galaxy collection install -r requirements.yml

ansible-rulebook -r hello_rulebook.yml -i inventory.ini -S .


