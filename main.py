from datetime import datetime as dt



class Tree():
    
    def __init__(self, species, fruit_name = None):
        # Tree starts out with 100 and is alive
        self.health = 100
        self.is_tree_alive = True
        self.species = species
        self.leaf_species =  (species or 'Unknown') + ' Leaf'
        # Tree starts with 0 for both height and width
        self.height = 0
        self.height_pre = 1
        self.width = 0
        self.width_pre = 1
        
        # Trees water 
        self.is_watered = True
        self.last_watered = dt.now()
        # self.moisture_density = 100  # percentage based will be factored in soil class
        # self.humidity = ? # will be based on the climate and weather classes
        # Multi Leaf system
        self.leaf_cluster_size = 1
    
class Root(Tree):
    def __init__(self, species):
        super().__init__(species=species)
        self.root_parent = 1
        self.root_parent_circumference = 1
        self.root_parent_length = 1
        self.root_child = self.root_parent_length * 2.35
        self.root_child_length = 1
        self.root_child_circumference = 1
        self.absorption_rate = 100
        
    def root_alive(self):
        if self.is_tree_alive and self.root_parent_length > 0:
            return True
        else:
            print("root is dead")
            return False
        
    def grow_root(self):
        if self.root_alive():
            self.root_parent_length += 1 * self.height_pre
            self.root_child_length = self.root_parent_length * 2.35
            print(f"{self.species} root has grown to {self.root_parent_length} in length")

class Branch(Tree):
    def __init__(self, species):
        super().__init__(species=species)
        self.branch_parent_length = 0
        self.branch_child_length = 0
        self.leaf_bud = 1
        self.fruit = False
        self.fruit_type = None
        
    def branch_alive(self):
        if self.is_tree_alive and self.branch_parent_length > 0:
            return True
        else:
            print("branch is dead")
            return False
        
    def grow_branch(self):
        if self.branch_alive():
            self.branch_parent_length += 1 * self.height_pre
            self.branch_child_length = self.branch_parent_length * 1.267
            print(f"{self.species} branch has grown to {self.branch_parent_length} in length")


class  Leaf(Tree, Branch):
    
    def __init__(self, w_preset, l_preset, species):
        super().__init__(species=species)  # ← This MUST be called first
        # Now self.species = 'Oak' and self.leaf_species = 'Oak Leaf'
        
        # Don't override self.species - just inherit it from Tree
        self.leaf_health = 100
        self.is_leaf_alive = True
        
        self.leaf_growth = 1
        self.leaf_growth_max = 5
        self.leaf_dimension_width = 0
        self.leaf_dimension_length = 0
        self.leaf_color = 'Green'
        self.leaf_surface_area = 0
        self.leaf_grow_W_preset = w_preset
        self.leaf_grow_L_preset = l_preset
        
    def leaf_alive(self):
        if self.is_leaf_alive and self.leaf_health > 0:
            return True
        else:
            print("leaf is dead")
            return False
        
    def grow_leaf(self):
        if self.leaf_alive():
            self.leaf_dimension_length += 1 * self.leaf_grow_L_preset
            self.leaf_dimension_width += 1 * self.leaf_grow_W_preset
            self.update_leaf_area()
            
    def update_leaf_area(self):
        if self.leaf_alive():
            self.leaf_surface_area = self.leaf_dimension_length * self.leaf_dimension_width 
            print(f"{self.leaf_species} area has increased {self.leaf_surface_area}")

leaf = Leaf(w_preset=1.5, l_preset=2.0, species='Oak')

print(leaf.leaf_species)