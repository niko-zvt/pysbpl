import setuptools
from Cython.Build import cythonize

# Relies on system-wide SBPL installation (e.g., via brew or /usr/local)
ext = setuptools.Extension(
    "pysbpl.sbpl",          # name of extension
    ["pysbpl/sbpl.pyx"],      # filename of our Pyrex/Cython source
    language="c++",    # this causes Pyrex/Cython to create C++ source
    include_dirs=[],
    extra_compile_args=["-std=c++11", "-Wno-cpp"],
    extra_link_args=[],
    libraries=["sbpl"],
    library_dirs=[],
    runtime_library_dirs=[],
)

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setuptools.setup(
    name = 'pysbpl',
    ext_modules=cythonize(
        [ext],
        compiler_directives={
            'language_level': '3',
            'embedsignature': True,
        },
    ),
    version="0.0.2",
    author="Edited by: Nikolai Zhivotenko",
    author_email="niko.zvt@gmail.com",
    description="Python bindings for SBPL",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/niko-zvt/pysbpl",
    packages=setuptools.find_packages(),
    include_package_data=True,
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: BSD3 License",
        "Operating System :: OS Independent",
    ],
    python_requires='>=3.6',
)
