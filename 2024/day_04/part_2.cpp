#include <iostream>
#include <vector>
#include <bit>
using namespace std;

int cntij(vector<string>& v, int i, int j)
{
	if (i == 0 || j == 0 || i == v.size() - 1 || j == v[0].size() - 1)
		return 0;
	if (v[i][j] != 'A')
		return 0;
	if (v[i - 1][j - 1] != 'M' && v[i - 1][j - 1] != 'S')
		return 0;
	if (v[i + 1][j + 1] != (v[i - 1][j - 1] == 'M' ? 'S' : 'M'))
		return 0;
	if (v[i - 1][j + 1] != 'M' && v[i - 1][j + 1] != 'S')
		return 0;
	if (v[i + 1][j - 1] != (v[i - 1][j + 1] == 'M' ? 'S' : 'M'))
		return 0;
	return 1;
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
			cnt += cntij(v, i, j);
		}
	}
	cout << cnt << endl;
	return 0;
}
