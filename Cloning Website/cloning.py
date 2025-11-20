from pywebcopy import save_webpage

kwargs = {'project_name': 'uniciv site'}

save_webpage(
    url='https://tcm-sec.com/',
    project_folder='pycopy/',
    **kwargs
)