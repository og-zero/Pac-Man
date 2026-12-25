from ..errors import ConfigError

def clean_name(name: str):
    return name.strip()

def is_valid(s):
    return all(c in 
               "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghij \
               klmnopqrstuvwxyz0123456789 " 
               for c in s)
    
def is_valid_name(name):
    if not isinstance(name, str) or not name.strip() \
        or len(name) > 10 or not is_valid(name):
        return False
    
    return True


def is_valid_score(num):
    if isinstance(num, bool):
        return False
    
    if not isinstance(num, int) or num < 0:
        return False
    
    return True