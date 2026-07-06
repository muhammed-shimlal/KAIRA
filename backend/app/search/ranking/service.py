from typing import List
from backend.app.providers.models.search import SearchResponse, SearchResult

class SearchRankingService:
    """Merges, deduplicates, and ranks search results from multiple providers."""

    @staticmethod
    def merge_and_rank(responses: List[SearchResponse]) -> SearchResponse:
        if not responses:
            return SearchResponse(query="", results=[])

        query = responses[0].query
        merged_results = []
        seen_urls = set()
        
        total_latency = 0.0
        total_tokens = 0
        total_cost = 0.0

        for response in responses:
            total_latency = max(total_latency, response.latency)
            total_tokens += response.token_usage
            total_cost += response.cost

            for result in response.results:
                url = result.url.lower().strip('/') if result.url else result.title.lower()
                if url not in seen_urls:
                    seen_urls.add(url)
                    merged_results.append(result)
        
        # Sort by confidence/score
        merged_results.sort(key=lambda x: (x.confidence, x.score), reverse=True)

        return SearchResponse(
            provider="SearchRankingService",
            query=query,
            results=merged_results,
            latency=total_latency,
            token_usage=total_tokens,
            cost=total_cost
        )
