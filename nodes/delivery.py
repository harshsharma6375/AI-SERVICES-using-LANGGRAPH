def delivery_node(state):
    if state['approved']:
        state['result'] = "workflow completed successfully"
    else:
        state['result'] = "workflow not approved, cannot deliver"
    return state    