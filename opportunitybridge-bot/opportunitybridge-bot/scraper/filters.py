class OpportunityFilter:
    def __init__(self, target_community="immigrants"):
        self.target_community = target_community
        self.keyword_banks = {
            "immigrants": {
                "positive": ["visa sponsorship", "relocation", "work permit", "international", "sponsorship", "global team"],
                "negative": ["us citizen", "security clearance", "must be local", "no sponsorship"]
            },
            "disabled": {
                "positive": ["remote-first", "flexible hours", "assistive", "accessibility", "inclusive", "ada compliant"],
                "negative": ["physical presence", "must commute", "onsite required"]
            }
        }

    def analyze_job(self, job):
        text = f"{job['title']} {job['description']}".lower()
        keywords = self.keyword_banks.get(self.target_community, self.keyword_banks["immigrants"])

        matched_keywords = []
        for keyword in keywords["positive"]:
            if keyword in text:
                matched_keywords.append(keyword)

        score = len(matched_keywords) * 10
        negative_matches = 0
        for keyword in keywords["negative"]:
            if keyword in text:
                negative_matches += 1
                score -= 15

        return {
            "community_match": len(matched_keywords) > 0 and negative_matches == 0,
            "score": max(0, score),
            "matched_keywords": matched_keywords,
            "negative_indicators": negative_matches
        }
