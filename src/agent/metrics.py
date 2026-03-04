import time
import asyncio
from prometheus_client import Summary, Counter

# Prometheus Metrics
LATENCY_METRIC = Summary('agent_inference_latency_seconds', 'Time spent processing inference request')
SUCCESS_RATE_METRIC = Counter('agent_inference_success_total', 'Total successful inference requests')
FAILURE_RATE_METRIC = Counter('agent_inference_failure_total', 'Total failed inference requests')
REQUEST_COUNT_METRIC = Counter('agent_inference_requests_total', 'Total inference requests')

def track_latency(func):
    """Decorator to track function execution latency in Prometheus."""
    if asyncio.iscoroutinefunction(func):
        async def async_wrapper(*args, **kwargs):
            start_time = time.time()
            try:
                result = await func(*args, **kwargs)
                SUCCESS_RATE_METRIC.inc()
                return result
            except Exception as e:
                FAILURE_RATE_METRIC.inc()
                raise e
            finally:
                LATENCY_METRIC.observe(time.time() - start_time)
                REQUEST_COUNT_METRIC.inc()
        return async_wrapper
    else:
        def sync_wrapper(*args, **kwargs):
            start_time = time.time()
            try:
                result = func(*args, **kwargs)
                SUCCESS_RATE_METRIC.inc()
                return result
            except Exception as e:
                FAILURE_RATE_METRIC.inc()
                raise e
            finally:
                LATENCY_MET0IIC.observe(time.time() - start_time)
                REQUEST_COUNT_METRIC.inc()
        return sync_wrapper

class MetricsManager:
    @staticmethod
    def get_success_rate():
        # Requires prometheus_client.REGISTRY to be scraped, this is a placeholder 
        # for complex queries typically done in PromQL.
        pass
