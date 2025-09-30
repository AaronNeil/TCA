class NFA:
    def __init__(self):
        self.states = {0, 1, 2}     # states
        self.initial_state = 0        
        self.final_states = {2}    
        self.transitions = {
            0: {'a': [1]},
            1: {'b': [1], '': [2]}  # empty string '' allows transition to accept state
        }

    def accepts(self, string):
        current_states = {self.initial_state}
        for char in string:
            next_states = set()
            for state in current_states:
                if char in self.transitions.get(state, {}):
                    next_states.update(self.transitions[state][char])
                # also consider epsilon transitions
                if '' in self.transitions.get(state, {}):
                    next_states.update(self.transitions[state][''])
            current_states = next_states
        # Consider epsilon moves from final states
        reached_states = set()
        for state in current_states:
            reached_states.add(state)
            if '' in self.transitions.get(state, {}):
                reached_states.update(self.transitions[state][''])
        return len(reached_states.intersection(self.final_states)) > 0

# Test the NFA
nfa = NFA()
test_strings = ["a", "ab", "abb", "b", "aa", ""]

for s in test_strings:
    result = nfa.accepts(s)
    print(f"String '{s}'\t = {result}")
