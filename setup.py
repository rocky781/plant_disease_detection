from setuptools import setup, find_packages

setup(
    name="cnnClassifier",
    version="1.0.0",
    description="Plant Disease Detection using CNN",
    author="Rakesh_A_RATHINAM_ARTS",
    packages=find_packages(),
    install_requires=[
        "tensorflow>=2.15.0",
        "pandas",
        "numpy",
        "matplotlib",
        "seaborn",
        "scikit-learn",
        "pyyaml",
        "python-box",
        "ensure",
        "tqdm",
        "joblib",
        "flask",
        "flask-cors",
        "gdown",
    ]
)
