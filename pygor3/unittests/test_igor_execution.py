import unittest
import pygor3 as p3
from pygor3 import IgorTask
from pygor3 import IgorModel
from pygor3 import generate
from pygor3 import naive_align
import pandas as pd
import os
from packaging.version import parse as parse_version
from pathlib import Path

class MyTestCase(unittest.TestCase):
    def test_igor_path(self):
        """Check if igor executable exists and works
        """
        print(p3.rcParams)
        self.assertIsInstance(p3.rcParams, dict)
        required_keys = {
            "paths.igor_prefix",
            "paths.igor_exec", 
            "paths.igor_data", 
            "paths.igor_models", 
            "paths.igor_src"
        }
        self.assertTrue( required_keys.issubset(p3.rcParams) )
        
        if p3.rcParams['paths.igor_exec']:
            self.assertTrue(os.path.isfile(p3.rcParams['paths.igor_exec']))
    
    def test_igor_version(self):
        igor_path = p3.run_get_igor_exec_path()
        cmd = igor_path + " -version" 
        cmd_output = p3.run_command(cmd)
        cmd_output = cmd_output.replace("IGoR", "").replace("version", "").replace(" ", "").replace("\n", "")
        # print(cmd_output)
        current_version = parse_version(cmd_output)
        required_version = parse_version("1.4.2")
        # print(current_version, required_version)
        self.assertGreaterEqual(current_version, required_version, "Current version should be greater than required version.")
        
    
    def test_igor_default_models(self):
        """ To check if pygor will be able to find default models
        """
        paths_igor_data = p3.rcParams['paths.igor_data']
        # print(paths_igor_data)
        self.assertTrue( os.path.isdir(paths_igor_data) )
        path_models = Path(p3.rcParams['paths.igor_data']) / "models" # print(path_models)
        self.assertTrue( os.path.isdir(path_models) )

        path_model_human = Path(p3.rcParams['paths.igor_data']) / "models" / "human" # print(path_model_human)
        self.assertTrue( os.path.isdir(path_model_human) )

        path_model_human_tcr_beta = Path(p3.rcParams['paths.igor_data']) / "models" / "human" / "tcr_beta" # print(path_model_human_tcr_beta)
        self.assertTrue( os.path.isdir(path_model_human_tcr_beta) )

        path_default_model_ref_genome = path_model_human_tcr_beta / "ref_genome" # print(path_default_model_ref_genome)
        self.assertTrue( os.path.isdir(path_default_model_ref_genome) )

        path_default_ref_genome_V = path_default_model_ref_genome / "genomicVs.fasta" # print(path_default_ref_genome_V)
        self.assertTrue( os.path.isfile(path_default_ref_genome_V) )

        path_default_ref_genome_J = path_default_model_ref_genome / "genomicJs.fasta" # print(path_default_ref_genome_J)
        self.assertTrue( os.path.isfile(path_default_ref_genome_J) )

        path_default_ref_genome_D = path_default_model_ref_genome / "genomicDs.fasta" # print(path_default_ref_genome_D)
        self.assertTrue( os.path.isfile(path_default_ref_genome_D) )

        path_default_V_anchors = path_default_model_ref_genome / "V_gene_CDR3_anchors.csv" # print(path_default_V_anchors)
        self.assertTrue( os.path.isfile(path_default_V_anchors) )

        path_default_J_anchors = path_default_model_ref_genome / "J_gene_CDR3_anchors.csv" # print(path_default_J_anchors)
        self.assertTrue( os.path.isfile(path_default_J_anchors) )

        path_example_default_models = path_model_human_tcr_beta / "models" # print(path_example_default_models)
        self.assertTrue( os.path.isdir(path_example_default_models) )

        path_example_default_model_params = path_example_default_models / "model_parms.txt" # print(path_example_default_model_params)
        self.assertTrue( os.path.isfile(path_example_default_model_params) )

        path_example_default_model_marginals = path_example_default_models / "model_marginals.txt" # print(path_example_default_model_marginals)
        self.assertTrue( os.path.isfile(path_example_default_model_marginals) )



if __name__ == '__main__':
    unittest.main()
