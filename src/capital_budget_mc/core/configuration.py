#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
configuration.py
---------------------
    Load simulation settings 
    Read YAML into a dictionary and validate required values 
"""

import yaml

with open("../../../config/simulation.yaml", "r") as file:
    config = yaml.safe_load(file)

# variables
iterations = config["simulation"]["iterations"]
seed = config["simulation"]["random_seed"]
percentiles = config["analysis"]["percentiles"]

# validation

if iterations <= 0:
    raise ValueError("Iterations must be greater than zero.")



def load_configuration(file_path: str) -> dict:
    """
    Load simulation configuration from a YAML file.

    Parameters
    ----------
    file_path : str
        Path to the YAML configuration file.

    Returns
    -------
    dict
        Project and simulation configuration.
    """

    # Read the YAML file

    # Return the dictionary
    pass