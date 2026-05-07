import os
import networkx as nx

class GraphBuilder:
    '''
    GraphBuilder is responsible for constructing a graph representation of financial transactions.
    Uses static methods to create nodes and edges based on transaction data.
    '''
    @staticmethod
    def build_graph(transcaction: dict):
        try:
            print(f"\n\nFinrixAI: Building graph for transaction: {transcaction['transaction_id']}")
            graph = nx.Graph()
            sender = transcaction['sender']
            receiver = transcaction['receiver']
            device = transcaction['device_id']
            amount = transcaction['amount']
            location = transcaction['location']
            print(f"\n\nFinrixAI: Adding nodes and edges to graph")
            graph.add_node(sender, type='account')
            graph.add_node(receiver, type='account')
            graph.add_node(device, type='device')
            graph.add_edge(sender, receiver, type='transaction', amount=amount, location=location)
            graph.add_edge(sender, device, type='used_device')
            print(f"\n\nFinrixAI: Graph built with {graph.number_of_nodes()} nodes and {graph.number_of_edges()} edges")
            return graph
        
        except Exception as e:
            print(f"\n\nFinrixAI: Error building graph: {e}")
            return nx.Graph()

    @staticmethod
    def summarize_graph(graph):
        print(f"\n\nFinrixAI: Summarizing graph with {graph.number_of_nodes()} nodes and {graph.number_of_edges()} edges")
        return {
            "nodes": list(graph.nodes(data=True)),
            "edges": list(graph.edges(data=True))
        }

    @staticmethod
    def visualize_graph(graph):
        try:
            print(f"\n\nFinrixAI: Visualizing graph with {graph.number_of_nodes()} nodes and {graph.number_of_edges()} edges")
            import matplotlib.pyplot as plt
            pos = nx.spring_layout(graph)
            node_colors = ['lightblue' if graph.nodes[node]['type'] == 'account' else 'lightgreen' for node in graph.nodes]
            nx.draw(graph, pos, with_labels=True, node_color=node_colors, node_size=700, font_size=10)
            edge_labels = {(u, v): f"{d['type']} (${d['amount']})" for u, v, d in graph.edges(data=True) if d['type'] == 'transaction'}
            nx.draw_networkx_edge_labels(graph, pos, edge_labels=edge_labels)
            plt.show()
        except Exception as e:
            print(f"\n\nFinrixAI: Error visualizing graph: {e}")