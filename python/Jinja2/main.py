#%%
import os
from jinja2 import Template
#get current script directory
workingdir = os.path.dirname(os.path.abspath(__file__))
# %%

print(Template("Hello {{ name }}!").render(name="World"))
# %%
