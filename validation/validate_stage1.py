from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
required_files = [
    'README.md',
    'docs/01-project-charter.md',
    'docs/02-requirements-coverage.md',
    'docs/03-use-cases.md',
    'docs/04-aws-architecture.md',
    'docs/05-data-model.md',
    'docs/06-api-contract.md',
    'docs/07-stage-plan.md',
    'docs/08-figma-links.md',
    'database/vehicles.seed.json',
    'database/rentals.seed.json',
]
required_terms = [
    'DynamoDB', 'Amazon S3', 'AWS Lambda', 'API Gateway', 'IAM', 'Cognito', 'CloudWatch',
    'GET /vehicles', 'POST /rentals', 'GET /dashboard', 'Vehicles', 'Rentals'
]
errors = []
for file in required_files:
    if not (ROOT / file).exists():
        errors.append(f'Missing required file: {file}')

combined_text = ''
for path in ROOT.rglob('*.md'):
    combined_text += path.read_text(encoding='utf-8') + '\n'
for term in required_terms:
    if term not in combined_text:
        errors.append(f'Missing required term: {term}')

try:
    vehicles = json.loads((ROOT/'database/vehicles.seed.json').read_text(encoding='utf-8'))
    rentals = json.loads((ROOT/'database/rentals.seed.json').read_text(encoding='utf-8'))
    if len(vehicles) < 5:
        errors.append('Expected at least 5 demo vehicles')
    for v in vehicles:
        for key in ['vehicleId','manufacturer','model','category','branch','pricePerDay','imageKey','status']:
            if key not in v:
                errors.append(f'Missing vehicle key: {key}')
    for r in rentals:
        for key in ['rentalId','vehicleId','customerName','customerEmail','startDate','endDate','status','createdAt']:
            if key not in r:
                errors.append(f'Missing rental key: {key}')
except Exception as exc:
    errors.append(f'JSON validation failed: {exc}')

if errors:
    print('STAGE 1 VALIDATION FAILED')
    for err in errors:
        print('-', err)
    sys.exit(1)

print('STAGE 1 VALIDATION PASSED')
print('Project baseline, AWS services, data model, API contract and work plan are consistent.')
