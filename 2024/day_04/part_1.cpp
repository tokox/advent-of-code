#include <iostream>
#include <vector>
#include <bit>
using namespace std;

int cntij(vector<string>& v, int i, int j, const string& s)
{
	auto sg = [&] (int x, int y) -> char
		{
			return (x < 0 || x >= (int) v.size() || y < 0 || y >= (int) v[x].size()) ? '\0' : v[x][y];
		};
	unsigned int c = (1 << 9) - 1;
	for (int m = 0; m < (int) s.size(); m++)
	{
		int n = 0;
		for (int x = -1; x <= 1; x++)
		{
			for (int y = -1; y <= 1; y++, n++)
			{
				if (sg(i + x * m, j + y * m) != s[m])
					c &= ~(1 << n);
			}
		}
	}
	return popcount(c);
}

int main()
{
	vector<string> v;
	do
	{
		v.push_back("");
	}
	while (getline(cin, v.back()));
	if (v.back().empty())
		v.pop_back();
	int cnt = 0;
	for (int i = 0; i < (int) v.size(); i++)
	{
		for (int j = 0; j < (int) v[i].size(); j++)
		{
			cnt += cntij(v, i, j, "XMAS");
		}
	}
	cout << cnt << endl;
	return 0;
}
