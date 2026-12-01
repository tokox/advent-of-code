#include <iostream>
#include <vector>
#include <unordered_set>
#include <sstream>
using namespace std;

int main()
{
	vector<pair<int, int>> r;
	string s;
	while (getline(cin, s) && !s.empty())
	{
		r.push_back(make_pair((s[0] - '0') * 10 + s[1] - '0', (s[3] - '0') * 10 + s[4] - '0'));
	}
	vector<vector<int>> v;
	while (getline(cin, s))
	{
		v.push_back({});
		for (int i = 0; i + 1 < (int) s.size(); i += 3)
		{
			v.back().push_back((s[i] - '0') * 10 + s[i + 1] - '0');
		}
	}
	int sum = 0;
	for (auto& e : v)
	{
		bool ok = true;
		unordered_set<int> p;
		for (auto& a : e)
		{
			for (auto& [n, m] : r)
			{
				if (n != a)
					continue;
				if (p.contains(m))
				{
					ok = false;
					break;
				}
			}
			if (!ok)
				break;
			p.insert(a);
		}
		if (ok)
		{
			sum += e[e.size() / 2];
		}
	}
	cout << sum << endl;


	return 0;
}
