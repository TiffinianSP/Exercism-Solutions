"""Module to find out the transcribed RNA strand"""
dict_of_proteins = {"G": "C", "C": "G", "T": "A", "A": "U"}
def to_rna(dna_strand):
    """Function to find out the transcribed RNA strand"""
    return "".join(dict_of_proteins[strand] for strand in dna_strand)
