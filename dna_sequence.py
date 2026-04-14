"""
Handles the nucleotide base sequence.
"""
class DNASequence:
    def __init__(self, sequence):
        self.sequence = sequence.upper()
        self.validate_sequence()
        

    def __init__(self, sequence):
        self.sequence = sequence.upper()
        self.validate_sequence()
        

    def get_complementary(self):
        comp = {'A': 'T', 'T': 'A', 'C': 'G', 'G': 'C'}
        return ''.join(comp[base] for base in self.sequence)
        
