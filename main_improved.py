from datetime import datetime as dt


class Tree:
    """Main tree class that manages the overall tree state and contains its components."""
    
    def __init__(self, species):
        # Core tree attributes
        self.species = species
        self.health = 100
        self.is_alive = True
        self.height = 0
        self.width = 0
        self.age_days = 0
        
        # Water management
        self.is_watered = True
        self.last_watered = dt.now()
        
        # Growth modifiers
        self.height_multiplier = 1.0
        self.width_multiplier = 1.0
        
        # Components - Tree HAS these parts
        self.root = Root(parent_tree=self)
        self.branches = []  # Can have multiple branches
        self.leaves = []    # Can have multiple leaves
        
    def check_health(self):
        """Update tree alive status based on health."""
        if self.health <= 0:
            self.is_alive = False
            print(f"{self.species} tree has died.")
        return self.is_alive
    
    def grow_tree(self):
        """Coordinate growth of all tree components."""
        if not self.is_alive:
            print(f"{self.species} is dead and cannot grow.")
            return
        
        # Roots grow first (foundation)
        self.root.grow()
        
        # Then branches grow
        for branch in self.branches:
            branch.grow()
        
        # Finally leaves grow
        for leaf in self.leaves:
            leaf.grow()
        
        # Update tree dimensions based on components
        self.height = self.root.parent_length + sum(b.parent_length for b in self.branches)
        self.age_days += 1
        print(f"{self.species} tree is now {self.age_days} days old, {self.height:.1f} units tall")
    
    def add_branch(self):
        """Add a new branch to the tree."""
        if self.is_alive:
            new_branch = Branch(parent_tree=self)
            self.branches.append(new_branch)
            print(f"New branch added to {self.species} tree (total: {len(self.branches)})")
            return new_branch
        return None
    
    def add_leaf(self, branch=None, w_preset=1.5, l_preset=2.0):
        """Add a new leaf to the tree, optionally attached to a specific branch."""
        if self.is_alive:
            new_leaf = Leaf(parent_tree=self, branch=branch, w_preset=w_preset, l_preset=l_preset)
            self.leaves.append(new_leaf)
            if branch:
                branch.leaves.append(new_leaf)
            print(f"New {self.species} leaf added (total: {len(self.leaves)})")
            return new_leaf
        return None


class Root:
    """Root system - component of a tree, not a subclass."""
    
    def __init__(self, parent_tree):
        self.parent_tree = parent_tree
        
        # Root dimensions
        self.parent_length = 1  # Start at 1 so it can grow immediately
        self.parent_circumference = 1
        self.child_count = 0
        self.child_total_length = 0
        
        # Root properties
        self.absorption_rate = 100  # Water/nutrient absorption efficiency
        
    def is_alive(self):
        """Check if root is alive based on parent tree status."""
        return self.parent_tree.is_alive and self.parent_length > 0
    
    def grow(self):
        """Grow the root system."""
        if not self.is_alive():
            return
        
        growth = 1 * self.parent_tree.height_multiplier
        self.parent_length += growth
        
        # Child roots grow proportionally
        self.child_total_length = self.parent_length * 2.35
        self.child_count = max(1, int(self.parent_length / 2))  # More roots as tree grows
        
        print(f"{self.parent_tree.species} root: {self.parent_length:.1f} units, "
              f"{self.child_count} root branches, total child length: {self.child_total_length:.1f}")


class Branch:
    """Branch - component of a tree."""
    
    def __init__(self, parent_tree):
        self.parent_tree = parent_tree
        
        # Branch dimensions
        self.parent_length = 1  # Start at 1 to allow immediate growth
        self.child_length = 0
        self.circumference = 0.5
        
        # Branch properties
        self.leaves = []  # Leaves attached to this branch
        self.has_fruit = False
        self.fruit_type = None
        self.leaf_capacity = 10  # Maximum leaves this branch can support
        
    def is_alive(self):
        """Check if branch is alive based on parent tree status."""
        return self.parent_tree.is_alive and self.parent_length > 0
    
    def grow(self):
        """Grow the branch."""
        if not self.is_alive():
            return
        
        growth = 1 * self.parent_tree.height_multiplier
        self.parent_length += growth
        self.child_length = self.parent_length * 1.267
        self.circumference += 0.1
        
        print(f"{self.parent_tree.species} branch: {self.parent_length:.1f} units long, "
              f"{len(self.leaves)}/{self.leaf_capacity} leaves")
    
    def can_support_more_leaves(self):
        """Check if branch can support more leaves."""
        return len(self.leaves) < self.leaf_capacity


class Leaf:
    """Leaf - component of a tree, optionally attached to a branch."""
    
    def __init__(self, parent_tree, branch=None, w_preset=1.5, l_preset=2.0):
        self.parent_tree = parent_tree
        self.branch = branch
        
        # Leaf dimensions
        self.width = 0
        self.length = 0
        self.surface_area = 0
        
        # Leaf properties
        self.health = 100
        self.color = 'Green'
        self.growth_stage = 0  # 0=bud, 1-4=growing, 5=mature
        self.max_growth_stage = 5
        
        # Growth rates
        self.width_preset = w_preset
        self.length_preset = l_preset
        
        # Identification
        self.species_name = f"{parent_tree.species} Leaf"
        
    def is_alive(self):
        """Check if leaf is alive."""
        return self.parent_tree.is_alive and self.health > 0
    
    def grow(self):
        """Grow the leaf."""
        if not self.is_alive():
            return
        
        if self.growth_stage >= self.max_growth_stage:
            # Leaf is fully grown
            return
        
        # Grow dimensions
        self.length += self.length_preset
        self.width += self.width_preset
        self.growth_stage += 1
        
        # Update surface area
        self.update_surface_area()
        
    def update_surface_area(self):
        """Calculate leaf surface area for photosynthesis."""
        old_area = self.surface_area
        self.surface_area = self.length * self.width
        
        if self.surface_area > old_area:
            print(f"{self.species_name}: {self.surface_area:.2f} units² "
                  f"(stage {self.growth_stage}/{self.max_growth_stage})")


# Demo: Create and grow a tree
if __name__ == "__main__":
    print("=== Growing an Oak Tree ===\n")
    
    # Create the tree
    oak = Tree(species='Oak')
    
    # Add initial branches and leaves
    branch1 = oak.add_branch()
    branch2 = oak.add_branch()
    
    # Add leaves to branches
    oak.add_leaf(branch=branch1, w_preset=1.5, l_preset=2.0)
    oak.add_leaf(branch=branch1, w_preset=1.3, l_preset=2.2)
    oak.add_leaf(branch=branch2, w_preset=1.6, l_preset=1.8)
    
    print("\n--- Growth Cycle 1 ---")
    oak.grow_tree()
    
    print("\n--- Growth Cycle 2 ---")
    oak.grow_tree()
    
    print("\n--- Growth Cycle 3 ---")
    oak.add_leaf(branch=branch2, w_preset=1.4, l_preset=2.1)
    oak.grow_tree()
    
    print(f"\n=== Final Stats ===")
    print(f"Tree: {oak.species}")
    print(f"Age: {oak.age_days} days")
    print(f"Height: {oak.height:.1f} units")
    print(f"Health: {oak.health}")
    print(f"Branches: {len(oak.branches)}")
    print(f"Leaves: {len(oak.leaves)}")
    print(f"Root depth: {oak.root.parent_length:.1f} units")
