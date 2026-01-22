import time
import random
import json
from enum import Enum
from typing import List, Dict, Optional
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.text import Text

console = Console()

class Domain(Enum):
    SECURITY = "Security"
    PRODUCT = "Product Features"
    COMPLIANCE = "Compliance & Legal"
    UNCERTAIN = "Uncertain"

class SemanticRouter:
    """
    Simulates a semantic router that classifies RFP questions into domains
    based on keywords and intent.
    """
    def __init__(self):
        console.log("[bold blue]Initializing Semantic Router...[/bold blue]")
        time.sleep(1.2)
        # Keywords map for simulation
        self.routes = {
            Domain.SECURITY: ["encryption", "sso", "soc2", "penetration", "access control", "firewall"],
            Domain.PRODUCT: ["api", "integration", "workflow", "dashboard", "analytics", "users"],
            Domain.COMPLIANCE: ["gdpr", "ccpa", "iso", "data retention", "contract", "liability"]
        }

    def route(self, query: str) -> Domain:
        """Determines the domain of the query."""
        query_lower = query.lower()
        
        # Simulate neural processing time
        time.sleep(0.5)
        
        for domain, keywords in self.routes.items():
            if any(k in query_lower for k in keywords):
                return domain
        return Domain.UNCERTAIN

class RAGNode:
    """
    Simulates a specialized RAG node for a specific domain.
    """
    def __init__(self, domain: Domain, knowledge_base: List[str]):
        self.domain = domain
        self.knowledge_base = knowledge_base
        console.log(f"[green]Loaded RAG Node: {domain.value}[/green]")
        time.sleep(0.3)

    def retrieve(self, query: str) -> str:
        """Simulates retrieving relevant context."""
        time.sleep(0.8) # Simulate vector search
        return f"Context retrieved from {self.domain.value} DB for: '{query}'"

    def generate_answer(self, query: str, context: str) -> str:
        """Simulates LLM generation."""
        time.sleep(1.5) # Simulate generation
        
        # Pre-defined answers for specific queries to look realistic in logs
        if "soc2" in query.lower():
            return "Yes, we are SOC2 Type II compliant. Our report is available upon request under NDA."
        elif "sso" in query.lower():
            return "We support SAML 2.0 and OIDC for SSO, integrating with Okta, Azure AD, and OneLogin."
        elif "api" in query.lower():
            return "Our REST API offers full coverage of platform features with a rate limit of 1000 req/min."
        elif "gdpr" in query.lower():
            return "We are fully GDPR compliant, including data portability and right-to-be-forgotten workflows."
        
        return f"Generated detailed response for {self.domain.value} inquiry regarding '{query}'."

class RFPResponseEngine:
    def __init__(self):
        self.router = SemanticRouter()
        self.nodes = {
            Domain.SECURITY: RAGNode(Domain.SECURITY, ["Security Policy v4", "SOC2 Report"]),
            Domain.PRODUCT: RAGNode(Domain.PRODUCT, ["API Docs", "User Guide"]),
            Domain.COMPLIANCE: RAGNode(Domain.COMPLIANCE, ["DPA", "Privacy Policy"])
        }

    def process_question(self, question: str):
        console.print(f"\n[bold white]Processing Question:[/bold white] '{question}'")
        
        # Step 1: Route
        domain = self.router.route(question)
        console.print(f"  [yellow]→ Routed to:[/yellow] [bold cyan]{domain.value}[/bold cyan]")
        
        if domain == Domain.UNCERTAIN:
            console.print("  [red]! Manual Review Required[/red]")
            return {
                "question": question,
                "domain": "Manual Review",
                "answer": "Flagged for human expert review."
            }

        # Step 2: Retrieve & Generate
        node = self.nodes[domain]
        context = node.retrieve(question)
        console.print(f"  [dim]→ Context retrieved ({len(context)} bytes)[/dim]")
        
        answer = node.generate_answer(question, context)
        console.print(f"  [green]✓ Answer Generated[/green]")
        
        return {
            "question": question,
            "domain": domain.value,
            "answer": answer
        }

def main():
    console.rule("[bold magenta]Autonomous RFP Response Engine[/bold magenta]")
    
    engine = RFPResponseEngine()
    
    table = Table(title="RFP Response Summary", show_header=True, header_style="bold magenta")
    table.add_column("Question", style="dim", width=40)
    table.add_column("Domain", style="cyan")
    table.add_column("Generated Response", style="white")

    questions = [
        "Do you have SOC2 Type II certification?",
        "How does your API handle rate limiting?",
        "Are you GDPR compliant for EU customers?",
        "Can we integrate with custom SQL databases?" 
    ]

    results = []
    
    with console.status("[bold green]Processing RFP Batch...[/bold green]", spinner="dots"):
        for q in questions:
            result = engine.process_question(q)
            results.append(result)
            # Add to table for final output
            table.add_row(
                result["question"], 
                result["domain"], 
                result["answer"]
            )
            time.sleep(1)

    console.print("\n")
    console.print(table)
    console.print("\n[bold green]RFP Batch Complete. All responses exported.[/bold green]")

if __name__ == "__main__":
    main()
