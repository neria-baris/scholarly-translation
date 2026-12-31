import unittest
from types import SimpleNamespace

from scholarly_translation.models.adapter import CacheablePrompt, OpenAITextGenerationAdapter, compute_estimate


class PricingEstimateTests(unittest.TestCase):
    def test_missing_usage_not_metered(self):
        self.assertEqual(compute_estimate("not_metered"), "not_metered")

    def test_empty_dict_not_metered(self):
        self.assertEqual(compute_estimate({}), "not_metered")

    def test_negative_field_not_metered(self):
        self.assertEqual(compute_estimate({"input": -1}), "not_metered")

    def test_non_numeric_field_not_metered(self):
        self.assertEqual(compute_estimate({"input": "lots"}), "not_metered")

    def test_bool_field_not_metered(self):
        self.assertEqual(compute_estimate({"input": True}), "not_metered")

    def test_valid_usage_computes_expected_cost(self):
        usage = {"input": 3_000_000, "output": 1_000_000, "cached": 1_000_000, "cache_write": 1_000_000}
        # Input total includes both cached and cache-write tokens.
        self.assertAlmostEqual(compute_estimate(usage), 0.735)

    def test_cached_tokens_are_not_charged_twice(self):
        self.assertAlmostEqual(compute_estimate({"input": 1_000_000, "output": 0, "cached": 1_000_000}), 0.01)

    def test_missing_required_usage_is_not_metered(self):
        self.assertEqual(compute_estimate({"input": 10}), "not_metered")

    def test_subtoken_count_exceeding_input_is_not_metered(self):
        self.assertEqual(compute_estimate({"input": 10, "output": 1, "cached": 11}), "not_metered")

    def test_wrong_pricing_version_not_metered(self):
        self.assertEqual(compute_estimate({"input": 1}, pricing_version="1999-01-01"), "not_metered")


def make_usage(input_tokens=10, output_tokens=5, cached=0, reasoning=0, cache_write=0):
    return SimpleNamespace(
        input_tokens=input_tokens,
        output_tokens=output_tokens,
        input_tokens_details=SimpleNamespace(cached_tokens=cached, cache_write_tokens=cache_write),
        output_tokens_details=SimpleNamespace(reasoning_tokens=reasoning),
    )


class OpenAIAdapterFakeClientTests(unittest.TestCase):
    def generate(self, **response):
        client = SimpleNamespace(responses=SimpleNamespace(create=lambda **kwargs: SimpleNamespace(**response)))
        return OpenAITextGenerationAdapter(client=client).generate("prompt", "gpt-6-luna")

    def test_the_keys_of_an_answer_are_required_by_a_strict_schema(self):
        calls = []
        client = SimpleNamespace(responses=SimpleNamespace(create=lambda **kwargs: calls.append(kwargs) or SimpleNamespace(
            status="completed", output_text="{}", usage=None, model=kwargs["model"])))
        for keys in (["1.1", "1.2"], None):
            OpenAITextGenerationAdapter(client=client, max_output_tokens=100).generate(
                CacheablePrompt("book", "request", keys), "gpt-6-luna")
        form = calls[0]["text"]["format"]
        self.assertTrue(form["strict"])
        self.assertEqual((form["schema"]["required"], list(form["schema"]["properties"]),
                          form["schema"]["additionalProperties"]), (["1.1", "1.2"], ["1.1", "1.2"], False))
        self.assertNotIn("text", calls[1])

    def test_successful_call_reports_text_and_usage(self):
        result = self.generate(status="completed", output_text="hello world", usage=make_usage())
        self.assertEqual(result.status, "completed")
        self.assertEqual(result.text, "hello world")
        self.assertEqual(result.token_usage, {"input": 10, "output": 5, "cached": 0, "cache_write": 0, "reasoning": 0})

    def test_incomplete_response_with_text_is_failure(self):
        result = self.generate(status="incomplete", output_text="partial", usage=make_usage())
        self.assertEqual(result.status, "failed_empty_response")
        self.assertIsNone(result.text)

    def test_missing_usage_is_not_metered(self):
        result = self.generate(status="completed", output_text="hi", usage=None)
        self.assertEqual(result.token_usage, "not_metered")


if __name__ == "__main__":
    unittest.main()
