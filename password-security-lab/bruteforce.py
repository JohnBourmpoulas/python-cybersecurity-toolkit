"""Demonstrates why predictable passwords are weak using a fixed synthetic password and offline comparison."""

# Fixed synthetic data for an offline educational demonstration.
DEMO_PASSWORD = 'demo123'
CANDIDATES = ['password', '123456', 'demo123', 'example']

if __name__ == '__main__':
    # Compare sample candidates without contacting any account or service.
    for attempt, candidate in enumerate(CANDIDATES, start=1):
        print(f'Checking sample {attempt}')
        if candidate == DEMO_PASSWORD:
            print('The synthetic password was predictable.')
            break
    else:
        print('No sample matched.')
