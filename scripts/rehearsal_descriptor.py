"""Rehearsal stand-in for the provider check: both files name one repository."""
import json

config = json.load(open('tracker/config.json', encoding='utf-8'))
delivery = json.load(open('delivery.json', encoding='utf-8'))
assert delivery['project']['repository'] == 'https://github.com/' + config['project']['repository']
print('ok')
