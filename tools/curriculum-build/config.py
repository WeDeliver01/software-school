import sys as _s
exec(open(f'{SP}/cfg_common.py', encoding='utf-8').read())
exec(open(f'{SP}/cfg_enrich.py', encoding='utf-8').read())
for f in _s.argv[2].split(',') if len(_s.argv) > 2 else ['cfg_m01.py', 'cfg_m02.py', 'cfg_m03.py', 'cfg_m04.py', 'cfg_m05.py', 'cfg_m06.py', 'cfg_m07.py', 'cfg_m08.py', 'cfg_cap.py', 'cfg_rest.py']:
    exec(open(f'{SP}/' + f, encoding='utf-8').read())
exec(open(f'{SP}/ai_build.py', encoding='utf-8').read())
