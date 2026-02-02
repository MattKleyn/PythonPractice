import requests
import hashlib
import sys

def request_api_data(query_string):
    url = 'https://api.pwnedpasswords.com/range/' + query_string
    res = requests.get(url)
    if res.status_code != 200:
        raise RuntimeError(f'Error fetching: {res.status_code}, check the api and try agian.')
    return res

def get_password_leaks_count(hashes, hashes_to_check):
    hashes = (line.split(":") for line in hashes.text.splitlines())
    for h, count in hashes:
        if h == hashes_to_check:
            return count
    return 0

def pwnd_api_check(password):
    sha1password = hashlib.sha1(password.encode('utf-8')).hexdigest().upper()
    first_5_char, tail = sha1password[:5], sha1password[5:]
    response = request_api_data(first_5_char)
    print(response)
    return get_password_leaks_count(response, tail)

def main(args):
    for password in args:
        count = pwnd_api_check(password)
        if count:
            print(f'{password} was found {count} times, consider changing your password.')
        else:
            print(f'{password} was NOT found, carry on.')
    return 'done'

sys.exit(main(sys.argv[1:]))