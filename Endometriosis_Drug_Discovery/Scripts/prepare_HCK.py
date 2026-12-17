
from Bio.PDB import PDBParser, PDBIO

input_file = "HCK_1QCF.pdb"
output_file = "HCK_unphosphorylated_TYR527.pdb"

parser = PDBParser(QUIET=True)
structure = parser.get_structure("HCK", input_file)

for model in structure:
    for chain in model:
        for residue in list(chain):
            # Remove the original ligand and water
            if residue.resname == "PP1" or residue.resname == "HOH":
                chain.detach_child(residue.id)
                continue

            # Convert phosphorylated PTR 527 to ordinary TYR
            if residue.resname == "PTR" and residue.id[1] == 527:
                for atom_name in ["P", "O1P", "O2P", "O3P"]:
                    if residue.has_id(atom_name):
                        residue.detach_child(atom_name)

                residue.resname = "TYR"
                residue.id = (" ", residue.id[1], residue.id[2])

io = PDBIO()
io.set_structure(structure)
io.save(output_file)

print("New protein file created:", output_file)
