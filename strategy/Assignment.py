import numpy as np


def role_assignment(teammate_positions, formation_positions): 
    # Step 1: Create preference lists for players and roles
    print("🔴 FUNCTION STARTED")
    print(f"Total teammate_positions: {len(teammate_positions)}")
    print(f"Non-None positions: {sum(1 for p in teammate_positions if p is not None)}")
    player_preferences = {}
    role_preferences = {}
    
    # Only include players that have valid positions (not None)
    valid_players = []
    for player_idx in range(min(5, len(teammate_positions))):
        if teammate_positions[player_idx] is not None:
            valid_players.append(player_idx)
    
    print(f"Valid players: {[p+1 for p in valid_players]}")  # Debug
    
    # Step 2: Calculate distances and create preference lists
    # ONLY for valid players
    for player_idx in valid_players:
        distances = []
        for role_idx in range(len(formation_positions)):
            dist = np.linalg.norm(
                np.array(teammate_positions[player_idx]) - 
                np.array(formation_positions[role_idx])
            )
            distances.append((role_idx, dist))
        
        distances.sort(key=lambda x: x[1])
        player_preferences[player_idx] = [role_idx for role_idx, _ in distances]
    
    # Create role preferences (only consider valid players)
    for role_idx in range(len(formation_positions)):
        distances = []
        for player_idx in valid_players:
            dist = np.linalg.norm(
                np.array(formation_positions[role_idx]) - 
                np.array(teammate_positions[player_idx])
            )
            distances.append((player_idx, dist))
        
        distances.sort(key=lambda x: x[1])
        role_preferences[role_idx] = [player_idx for player_idx, _ in distances]
    
    # Step 3: Run Gale-Shapley Algorithm
    unmatched_players = list(player_preferences.keys())
    current_matches = {}
    
    while unmatched_players:
        player_idx = unmatched_players.pop(0)
        
        for role_idx in player_preferences[player_idx]:
            if role_idx not in current_matches:
                current_matches[role_idx] = player_idx
                break
            else:
                current_player = current_matches[role_idx]
                role_pref_list = role_preferences[role_idx]
                
                if role_pref_list.index(player_idx) < role_pref_list.index(current_player):
                    current_matches[role_idx] = player_idx
                    unmatched_players.append(current_player)
                    break
    
    # Step 4: Convert to required output format
    point_preferences = {}
    for role_idx, player_idx in current_matches.items():
        unum = player_idx + 1
        point_preferences[unum] = formation_positions[role_idx]
    
    print(f"Returning point_preferences: {point_preferences}")
    return point_preferences
 
    


def pass_reciever_selector(player_unum, teammate_positions, final_target):
    
    # Input : Locations of all teammates and a final target you wish the ball to finish at
    # Output : Target Location in 2d of the player who is recieveing the ball
    #-----------------------------------------------------------#

    # Example
    pass_reciever_unum = player_unum + 1                  #This starts indexing at 1, therefore player 1 wants to pass to player 2
    
    if pass_reciever_unum != 12:
        target = teammate_positions[pass_reciever_unum-1] #This is 0 indexed so we actually need to minus 1 
    else:
        target = final_target 
    
    return target