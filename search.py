# search.py
# ---------
# Licensing Information:  You are free to use or extend these projects for
# educational purposes provided that (1) you do not distribute or publish
# solutions, (2) you retain this notice, and (3) you provide clear
# attribution to UC Berkeley, including a link to http://ai.berkeley.edu.
# 
# Attribution Information: The Pacman AI projects were developed at UC Berkeley.
# The core projects and autograders were primarily created by John DeNero
# (denero@cs.berkeley.edu) and Dan Klein (klein@cs.berkeley.edu).
# Student side autograding was added by Brad Miller, Nick Hay, and
# Pieter Abbeel (pabbeel@cs.berkeley.edu).


"""
In search.py, you will implement generic search algorithms which are called by
Pacman agents (in searchAgents.py).
"""

import util

class SearchProblem:
    """
    This class outlines the structure of a search problem, but doesn't implement
    any of the methods (in object-oriented terminology: an abstract class).

    You do not need to change anything in this class, ever.
    """

    def getStartState(self):
        """
        Returns the start state for the search problem.
        """
        util.raiseNotDefined()

    def isGoalState(self, state):
        """
          state: Search state

        Returns True if and only if the state is a valid goal state.
        """
        util.raiseNotDefined()

    def getSuccessors(self, state):
        """
          state: Search state

        For a given state, this should return a list of triples, (successor,
        action, stepCost), where 'successor' is a successor to the current
        state, 'action' is the action required to get there, and 'stepCost' is
        the incremental cost of expanding to that successor.
        """
        util.raiseNotDefined()

    def getCostOfActions(self, actions):
        """
         actions: A list of actions to take

        This method returns the total cost of a particular sequence of actions.
        The sequence must be composed of legal moves.
        """
        util.raiseNotDefined()


def tinyMazeSearch(problem):
    """
    Returns a sequence of moves that solves tinyMaze.  For any other maze, the
    sequence of moves will be incorrect, so only use this for tinyMaze.
    """
    from game import Directions
    s = Directions.SOUTH
    w = Directions.WEST
    return  [s, s, w, s, w, w, s, w]

def depthFirstSearch(problem):
    """
    Search the deepest nodes in the search tree first.

    Your search algorithm needs to return a list of actions that reaches the
    goal. Make sure to implement a graph search algorithm.

    To get started, you might want to try some of these simple commands to
    understand the search problem that is being passed in:

    print("Start:", problem.getStartState())
    print("Is the start a goal?", problem.isGoalState(problem.getStartState()))
    print("Start's successors:", problem.getSuccessors(problem.getStartState()))
    """
    "*** YOUR CODE HERE ***"
    # Use a stack for the nodes we need to explore next (LIFO)
    frontier = util.Stack()
    
    # Each entry in frontier: (current_state, path_taken)
    start_node = (problem.getStartState(), [])
    frontier.push(start_node)
    
    # Set to keep track of states we've already expanded
    visited = set()

    while not frontier.isEmpty():
        current_state, actions = frontier.pop()

        # If we hit the goal, we are done
        if problem.isGoalState(current_state):
            return actions

        # Graph search: only expand if we haven't seen this state yet
        if current_state not in visited:
            visited.add(current_state)
            
            for succ_state, succ_action, succ_cost in problem.getSuccessors(current_state):
                if succ_state not in visited:
                    # Create the new path by adding the current action
                    new_path = actions + [succ_action]
                    frontier.push((succ_state, new_path))
                    
    return []

def breadthFirstSearch(problem):
    """Search the shallowest nodes in the search tree first."""
    "*** YOUR CODE HERE ***"
    # BFS uses a Queue (FIFO)
    q = util.Queue()
    start = problem.getStartState()
    q.push((start, []))
    
    seen = [] # List or set works, set is faster for huge mazes
    seen.append(start)

    while not q.isEmpty():
        curr, path = q.pop()

        if problem.isGoalState(curr):
            return path

        for neighbor, move, cost in problem.getSuccessors(curr):
            if neighbor not in seen:
                seen.append(neighbor)
                q.push((neighbor, path + [move]))
                
    return []

def uniformCostSearch(problem):
    """Search the node of least total cost first."""
    "*** YOUR CODE HERE ***"
    # Priority Queue for UCS
    pq = util.PriorityQueue()
    pq.push((problem.getStartState(), []), 0)
    
    # Keep track of expanded states
    closed = set()

    while not pq.isEmpty():
        state, steps = pq.pop()

        if problem.isGoalState(state):
            return steps

        if state not in closed:
            closed.add(state)
            for nbr, act, cost in problem.getSuccessors(state):
                if nbr not in closed:
                    # Cumulative path cost
                    next_steps = steps + [act]
                    total_cost = problem.getCostOfActions(next_steps)
                    pq.push((nbr, next_steps), total_cost)
                    
    return []

def nullHeuristic(state, problem=None):
    """
    A heuristic function estimates the cost from the current state to the nearest
    goal in the provided SearchProblem.  This heuristic is trivial.
    """
    return 0

def aStarSearch(problem, heuristic=nullHeuristic):
    """Search the node that has the lowest combined cost and heuristic first."""
    "*** YOUR CODE HERE ***"
    # A* needs pq with f(n) = g(n) + h(n)
    frontier = util.PriorityQueue()
    start_pos = problem.getStartState()
    frontier.push((start_pos, []), heuristic(start_pos, problem))
    
    expanded = set()

    while not frontier.isEmpty():
        node, path = frontier.pop()

        if problem.isGoalState(node):
            return path

        if node not in expanded:
            expanded.add(node)
            for child, action, cost in problem.getSuccessors(node):
                if child not in expanded:
                    new_path = path + [action]
                    priority = problem.getCostOfActions(new_path) + heuristic(child, problem)
                    frontier.push((child, new_path), priority)
                    
    return []


# Abbreviations
bfs = breadthFirstSearch
dfs = depthFirstSearch
astar = aStarSearch
ucs = uniformCostSearch
